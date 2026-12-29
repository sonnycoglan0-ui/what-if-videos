#include <string.h>
// Black hole renderer: Schwarzschild light bending (units: Schwarzschild radius = 1), thin accretion disk in y=0,
// lensed starfield + nebula, and lit ellipsoid "characters" (also lensed, since rays are traced along bent paths).
// stdin per frame:  nobj camx camy camz tx ty tz fov rollRad diskIn diskOut diskBright time bhOn exposure
//                   then nobj lines: cx cy cz rx ry rz  r00 r01 r02 r10 r11 r12 r20 r21 r22  R G B  emit fade
// stdout: W*H*3 RGB float->u8 (tone mapped)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct { float x, y, z; } v3;
static inline v3 V(float x, float y, float z) { v3 r = {x, y, z}; return r; }
static inline v3 add(v3 a, v3 b) { return V(a.x + b.x, a.y + b.y, a.z + b.z); }
static inline v3 sub(v3 a, v3 b) { return V(a.x - b.x, a.y - b.y, a.z - b.z); }
static inline v3 mul(v3 a, float s) { return V(a.x * s, a.y * s, a.z * s); }
static inline v3 vm(v3 a, v3 b) { return V(a.x * b.x, a.y * b.y, a.z * b.z); }
static inline float dot(v3 a, v3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static inline v3 cross(v3 a, v3 b) { return V(a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x); }
static inline v3 nrm(v3 a) { return mul(a, 1.f / sqrtf(dot(a, a))); }
static inline float clampf(float x, float a, float b) { return x < a ? a : x > b ? b : x; }
static inline float mixf(float a, float b, float t) { return a + (b - a) * t; }
static inline v3 mixv(v3 a, v3 b, float t) { return add(a, mul(sub(b, a), t)); }
static inline float sstep(float a, float b, float x) { float t = clampf((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }
static float hash3(int x, int y, int z) { unsigned h = x * 374761393u + y * 668265263u + z * 2147483647u; h = (h ^ (h >> 13)) * 1274126177u; return (h ^ (h >> 16)) / 4294967295.f; }
static float vnoise(v3 p) {
    int ix = floorf(p.x), iy = floorf(p.y), iz = floorf(p.z); float fx = p.x - ix, fy = p.y - iy, fz = p.z - iz;
    fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy); fz = fz * fz * (3 - 2 * fz);
    float a = mixf(mixf(hash3(ix, iy, iz), hash3(ix + 1, iy, iz), fx), mixf(hash3(ix, iy + 1, iz), hash3(ix + 1, iy + 1, iz), fx), fy);
    float b = mixf(mixf(hash3(ix, iy, iz + 1), hash3(ix + 1, iy, iz + 1), fx), mixf(hash3(ix, iy + 1, iz + 1), hash3(ix + 1, iy + 1, iz + 1), fx), fy);
    return mixf(a, b, fz);
}
static float fbm(v3 p, int o) { float s = 0, a = .5f; for (int i = 0; i < o; i++) { s += a * vnoise(p); p = mul(p, 2.03f); a *= .5f; } return s; }

typedef struct { v3 c, r, col; float m[9]; float emit, fade, br, mat, aux; } Obj;
static int SHN = 2, AON = 4, DEPTH = 0;
#define AOD 1.6f
static float GCS = 2.0f; static int GX, GY, GZ; static v3 GMIN; static int *gstart = 0, *glist = 0, gcap = 0, gncell = 0; static __thread float gdepth;
static Obj ob[600]; static int no, W, H, ss, bhOn; static v3 GC; static float GR;
static float din, dout, dbright, T, expo, skym; static v3 LP, LC, AMB, CAM, SD;

static v3 sky_raw(v3 d) {
    // nebula
    float n = fbm(mul(d, 2.2f), 5), n2 = fbm(add(mul(d, 4.f), V(7, 3, 1)), 4);
    v3 c = add(mul(V(.10f, .03f, .18f), sstep(.45f, .8f, n) * 1.4f), mul(V(.02f, .07f, .16f), sstep(.5f, .8f, n2)));
    c = add(c, V(.004f, .004f, .012f));
    // stars: soft points on a direction grid (fine + coarse layers)
    for (int L = 0; L < 2; L++) {
        float sc = L ? 140.f : 420.f; v3 q = mul(d, sc); int ix = floorf(q.x), iy = floorf(q.y), iz = floorf(q.z);
        float h = hash3(ix + L * 91, iy, iz);
        if (h > (L ? .985f : .992f)) {
            v3 cc = V(ix + .5f, iy + .5f, iz + .5f); float dd = sqrtf(dot(sub(q, cc), sub(q, cc)));
            float b = expf(-dd * dd * (L ? 18.f : 30.f)) * (L ? 3.5f : 1.6f) * (h - (L ? .985f : .992f)) / (L ? .015f : .008f);
            v3 tint = mixv(V(.75f, .85f, 1.2f), V(1.2f, .9f, .7f), hash3(iz, ix, iy));
            c = add(c, mul(tint, b));
        }
    }
    return c;
}
#define SW 4096
#define SH 2048
static float *skytex;
static void build_sky(void) {
    skytex = malloc(sizeof(float) * 3 * SW * SH);
    #pragma omp parallel for schedule(dynamic, 8)
    for (int j = 0; j < SH; j++) for (int i = 0; i < SW; i++) {
        float ph = (i + .5f) / SW * 6.2831853f, th = (j + .5f) / SH * 3.14159265f;
        v3 c = sky_raw(V(sinf(th) * cosf(ph), cosf(th), sinf(th) * sinf(ph)));
        float *q = skytex + 3 * ((size_t)j * SW + i); q[0] = c.x; q[1] = c.y; q[2] = c.z;
    }
}
static v3 sky(v3 d) {
    float ph = atan2f(d.z, d.x); if (ph < 0) ph += 6.2831853f;
    float th = acosf(clampf(d.y, -1, 1));
    float fx = ph / 6.2831853f * SW - .5f, fy = th / 3.14159265f * SH - .5f;
    int x0 = (int)floorf(fx), y0 = (int)floorf(fy); float ax = fx - x0, ay = fy - y0;
    v3 c = V(0, 0, 0);
    for (int k = 0; k < 4; k++) {
        int xx = ((x0 + (k & 1)) % SW + SW) % SW, yy = clampf(y0 + (k >> 1), 0, SH - 1);
        float w = ((k & 1) ? ax : 1 - ax) * ((k >> 1) ? ay : 1 - ay); float *q = skytex + 3 * ((size_t)yy * SW + xx);
        c = add(c, mul(V(q[0], q[1], q[2]), w));
    }
    return c;
}
static v3 marsky(v3 d) {
    v3 sd = SD; float s = fmaxf(dot(d, sd), 0); float h = clampf(d.y, 0, 1);
    v3 c;
    if (skym < 1.5f) { // day: butterscotch, darker overhead; storm (skym 1..1.5) dims + browns
        c = mixv(V(.62f, .38f, .24f), V(.24f, .13f, .1f), powf(h, .5f));
        c = add(c, mul(V(1.f, .92f, .85f), powf(s, 600) * 5 + powf(s, 20) * .15f));
        float st = (skym - 1) * 2; c = mixv(c, V(.4f, .26f, .17f), clampf(st, 0, 1));
    } else { // blue sunset
        c = mixv(V(.22f, .13f, .11f), V(.03f, .03f, .06f), powf(h, .45f));
        c = add(c, mul(V(.2f, .45f, 1.0f), powf(s, 14) * .38f + powf(s, 90) * .8f));
        c = add(c, mul(V(.8f, .9f, 1), powf(s, 1500) * 3));
        v3 q = mul(d, 420); float hs = hash3((int)floorf(q.x), (int)floorf(q.y), (int)floorf(q.z));
        if (hs > .9975f && d.y > .25f) c = add(c, V(.6f, .6f, .7f));
    }
    if (d.y < 0) c = mul(c, .8f);
    return c;
}
static v3 earthsky(v3 d) {
    v3 sd = SD; float s = fmaxf(dot(d, sd), 0); float h = clampf(d.y, 0, 1);
    v3 c;
    if (skym > 3.25f && skym < 3.5f) { // sunset
        c = mixv(V(1.05f, .52f, .28f), V(.14f, .18f, .4f), powf(h, .45f)); c = add(c, mul(V(1.5f, .75f, .32f), powf(s, 8) * .5f + powf(s, 500) * 4));
        float cl = sstep(.55f, .75f, fbm(V(d.x / (d.y + .15f) * 2.f, 0, d.z / (d.y + .15f) * 2.f + T * .02f), 5)) * sstep(0, .15f, d.y);
        c = mixv(c, mul(V(1.3f, .65f, .45f), .9f), cl * .7f); if (d.y < 0) c = mul(c, .85f); return c; }
    if (skym > 3.05f && skym < 3.15f) { // overcast
        c = mixv(V(.62f, .64f, .66f), V(.42f, .45f, .5f), powf(h, .6f));
        float cl = fbm(V(d.x / (d.y + .2f) * 1.5f, T * .03f, d.z / (d.y + .2f) * 1.5f), 5); c = mul(c, .8f + .35f * cl);
        if (d.y < 0) c = mul(c, .8f); return c; }
    if (skym > 3.15f && skym < 3.25f) { c = mixv(V(.62f, .78f, .95f), V(.04f, .12f, .38f), powf(h, .35f)); c = add(c, mul(V(1.f, .95f, .85f), powf(s, 800) * 7 + powf(s, 12) * .25f)); if (d.y < 0) c = V(.85f, .88f, .92f); return c; }
    if (skym < 3.5f) { c = mixv(V(.6f, .72f, .88f), V(.16f, .37f, .8f), powf(h, .5f)); c = add(c, mul(V(1.f, .95f, .85f), powf(s, 800) * 6 + powf(s, 12) * .2f));
        float cl = sstep(.55f, .75f, fbm(V(d.x / (d.y + .15f) * 2.f, 0, d.z / (d.y + .15f) * 2.f + T * .02f), 5)) * sstep(0, .15f, d.y);
        c = mixv(c, V(.96f, .97f, 1.f), cl * .85f); }
    else { c = mixv(V(.06f, .08f, .16f), V(.01f, .015f, .04f), powf(h, .5f));
        v3 q = mul(d, 420); float hs = hash3((int)floorf(q.x), (int)floorf(q.y), (int)floorf(q.z)); if (hs > .997f && d.y > .05f) c = add(c, V(.7f, .7f, .8f)); }
    if (d.y < 0) c = mul(c, .85f);
    return c;
}
static v3 waterbg(v3 d) {
    // skym 5 = clear reef, 6 = murky North Sea, 7 = deep trench
    float h = d.y * .5f + .5f; v3 top, bot;
    if (skym < 5.5f) { top = V(.22f, .62f, .78f); bot = V(.01f, .1f, .22f); }
    else if (skym < 6.5f) { top = V(.2f, .36f, .32f); bot = V(.02f, .07f, .07f); }
    else { top = V(.02f, .05f, .1f); bot = V(.0f, .005f, .015f); }
    v3 c = mixv(bot, top, powf(h, 1.4f));
    if (skym < 6.5f) {
        float ang = atan2f(d.x, d.z);
        float rays = powf(fbm(V(ang * 6 + T * .15f, T * .1f, 0), 3), 3) * 3.f * sstep(0.f, .9f, d.y);
        c = add(c, mul(skym < 5.5f ? V(.5f, .8f, .8f) : V(.3f, .4f, .3f), rays * .35f));
        if (d.y > .55f) { float cs = fbm(V(d.x / d.y * 4 + T * .2f, d.z / d.y * 4, T * .3f), 4); c = add(c, mul(V(.7f, .9f, .9f), sstep(.5f, .7f, cs) * sstep(.55f, .9f, d.y) * (skym < 5.5f ? .8f : .35f))); }
    }
    return c;
}
static float caustic(v3 p) { float a = fbm(V(p.x * 1.3f + T * .35f, p.z * 1.3f, T * .45f), 3), b = fbm(V(p.x * 1.7f - T * .3f, p.z * 1.7f + 3, T * .4f), 3);
    float k = 1 - fabsf(a - b) * 4; return clampf(k, 0, 1); }
static v3 disk(v3 p, v3 rd, float *alpha) {
    float r = sqrtf(p.x * p.x + p.z * p.z);
    float u = (r - din) / (dout - din);
    float ang = atan2f(p.z, p.x), om = 2.2f * powf(r, -1.5f);
    float a2 = ang + om * T * 6;
    float swirl = fbm(V(cosf(a2) * r * .9f, sinf(a2) * r * .9f, r * 2.5f), 4);
    float rings = .78f + .22f * sinf(r * 5.f + swirl * 11);
    float temp = powf(clampf(1 - u, 0, 1), 1.6f);
    v3 hot = V(1.7f, 1.45f, 1.15f), mid = V(1.6f, .75f, .25f), cold = V(.6f, .12f, .05f);
    v3 col = temp > .5f ? mixv(mid, hot, (temp - .5f) * 2) : mixv(cold, mid, temp * 2);
    // doppler beaming: material orbits counter-clockwise seen from +y
    v3 vel = nrm(V(-p.z, 0, p.x)); float dop = 1 + .75f * dot(vel, mul(rd, -1)) * sqrtf(1 / fmaxf(r, 1.5f)) * 2.2f;
    dop = clampf(dop, .25f, 2.4f);
    float edge = sstep(0, .06f, u) * (1 - sstep(.7f, 1, u));
    float b = dbright * (.35f + 1.1f * swirl) * rings * edge * dop * dop * (1.4f - .9f * u);
    *alpha = clampf(edge * (.55f + .45f * swirl), 0, .97f);
    return mul(col, b);
}
static int hit_obj(Obj *o, v3 ro, v3 rd, float tmax, float *t, v3 *n) {
    v3 d0 = sub(ro, o->c);
    { float tc = clampf(-dot(d0, rd), 0, tmax); v3 q = add(d0, mul(rd, tc)); if (dot(q, q) > o->br * o->br) return 0; }
    v3 lo = V(o->m[0] * d0.x + o->m[3] * d0.y + o->m[6] * d0.z, o->m[1] * d0.x + o->m[4] * d0.y + o->m[7] * d0.z, o->m[2] * d0.x + o->m[5] * d0.y + o->m[8] * d0.z);
    v3 ld = V(o->m[0] * rd.x + o->m[3] * rd.y + o->m[6] * rd.z, o->m[1] * rd.x + o->m[4] * rd.y + o->m[7] * rd.z, o->m[2] * rd.x + o->m[5] * rd.y + o->m[8] * rd.z);
    if (o->mat > 99.5f) {
        float t0 = -1e30f, t1 = 1e30f; int ax = -1; float lov[3] = {lo.x, lo.y, lo.z}, ldv[3] = {ld.x, ld.y, ld.z}, rv[3] = {o->r.x, o->r.y, o->r.z};
        for (int k = 0; k < 3; k++) {
            if (fabsf(ldv[k]) < 1e-9f) { if (fabsf(lov[k]) > rv[k]) return 0; continue; }
            float ta = (-rv[k] - lov[k]) / ldv[k], tb = (rv[k] - lov[k]) / ldv[k]; if (ta > tb) { float s_ = ta; ta = tb; tb = s_; }
            if (ta > t0) { t0 = ta; ax = k; } if (tb < t1) t1 = tb; if (t0 > t1) return 0;
        }
        if (t1 < 0) return 0; float tt = t0 > 0 ? t0 : t1; if (tt > tmax || ax < 0) return 0;
        if (t0 <= 0) { // inside: normal of exit face
            float best = 1e30f; for (int k = 0; k < 3; k++) if (fabsf(ldv[k]) > 1e-9f) { float tb = ((ldv[k] > 0 ? rv[k] : -rv[k]) - lov[k]) / ldv[k]; if (tb < best) { best = tb; ax = k; } } }
        float lnv[3] = {0, 0, 0}; lnv[ax] = (lov[ax] + ldv[ax] * tt) > 0 ? 1.f : -1.f; v3 ln = V(lnv[0], lnv[1], lnv[2]);
        *t = tt; *n = V(o->m[0] * ln.x + o->m[1] * ln.y + o->m[2] * ln.z, o->m[3] * ln.x + o->m[4] * ln.y + o->m[5] * ln.z, o->m[6] * ln.x + o->m[7] * ln.y + o->m[8] * ln.z);
        return 1;
    }
    v3 ir = V(1 / o->r.x, 1 / o->r.y, 1 / o->r.z); v3 a = vm(lo, ir), b = vm(ld, ir);
    float A = dot(b, b), B = dot(a, b), C = dot(a, a) - 1, D = B * B - A * C;
    if (D < 0) return 0; float s = sqrtf(D), t0 = (-B - s) / A;
    if (t0 < 0) { t0 = (-B + s) / A; if (t0 < 0) return 0; }
    if (t0 > tmax) return 0;
    if ((int)(o->mat + .5f) == 9) {
        v3 q0 = add(lo, mul(ld, t0)); float r0 = sqrtf(q0.x * q0.x * ir.x * ir.x + q0.z * q0.z * ir.z * ir.z);
        if (r0 < o->aux) { float t1 = (-B + s) / A; if (t1 < 0 || t1 > tmax) return 0; v3 q1 = add(lo, mul(ld, t1));
            if (sqrtf(q1.x * q1.x * ir.x * ir.x + q1.z * q1.z * ir.z * ir.z) < o->aux) return 0; t0 = t1; } }
    *t = t0; v3 pl = add(lo, mul(ld, t0)); v3 ln = nrm(vm(pl, vm(ir, ir)));
    *n = V(o->m[0] * ln.x + o->m[1] * ln.y + o->m[2] * ln.z, o->m[3] * ln.x + o->m[4] * ln.y + o->m[5] * ln.z, o->m[6] * ln.x + o->m[7] * ln.y + o->m[8] * ln.z);
    return 1;
}
static v3 local_pt(Obj *o, v3 p) {
    v3 d = sub(p, o->c);
    v3 l = V(o->m[0] * d.x + o->m[3] * d.y + o->m[6] * d.z, o->m[1] * d.x + o->m[4] * d.y + o->m[7] * d.z, o->m[2] * d.x + o->m[5] * d.y + o->m[8] * d.z);
    return V(l.x / o->r.x, l.y / o->r.y, l.z / o->r.z);
}
static int cand(int i);
static int cand(int i) { Obj *g = &ob[i]; int m = (int)(g->mat + .5f); if (m >= 100) m -= 100; return !(g->br > 60 || m == 7 || m == 9 || g->emit > .5f || g->fade < .05f); }
static float occl_ao(v3 p, v3 d, float maxd) {
    int ix = (int)floorf((p.x - GMIN.x) / GCS), iy = (int)floorf((p.y - GMIN.y) / GCS), iz = (int)floorf((p.z - GMIN.z) / GCS);
    if (ix < 0 || iy < 0 || iz < 0 || ix >= GX || iy >= GY || iz >= GZ) return 1;
    int cell = (iz * GY + iy) * GX + ix; float tr = 1, tt; v3 nn;
    for (int k = gstart[cell]; k < gstart[cell + 1]; k++) { Obj *g = &ob[glist[k]];
        if (hit_obj(g, p, d, maxd, &tt, &nn)) { tr *= 1 - g->fade; if (tr < .02f) return 0; } }
    return tr;
}
static float occl(v3 p, v3 d, float maxd) {
    float tr = 1, tt; v3 nn;
    for (int i = 0; i < no; i++) { Obj *g = &ob[i]; int m = (int)(g->mat + .5f); if (m >= 100) m -= 100;
        if (g->br > 60 || m == 7 || m == 9 || g->emit > .5f || g->fade < .05f) continue;
        if (hit_obj(g, p, d, maxd, &tt, &nn)) { tr *= 1 - g->fade; if (tr < .02f) return 0; } }
    return tr;
}
static v3 onb(v3 n, float a, float b, float c) { v3 t = fabsf(n.y) < .9f ? nrm(cross(n, V(0, 1, 0))) : nrm(cross(n, V(1, 0, 0))); v3 bt = cross(n, t); return nrm(add(add(mul(t, a), mul(bt, b)), mul(n, c))); }
static v3 shade_obj(Obj *o, v3 p, v3 n, v3 rd) {
    int mat = (int)(o->mat + .5f); if (mat >= 100) mat -= 100;
    v3 lp = local_pt(o, p);
    if (mat == 2) { // sun surface: granulation + limb darkening, col = tint
        float g = fbm(add(mul(lp, 7.f), V(T * .15f, T * .1f, 0)), 5), g2 = fbm(add(mul(lp, 2.5f), V(0, T * .05f, 3)), 4);
        float mu = fmaxf(-dot(n, rd), 0); float limb = .35f + .65f * powf(mu, .45f);
        v3 c = mixv(mul(o->col, .55f), mixv(o->col, V(1.4f, 1.3f, 1.1f), .35f), g * 1.2f);
        c = mul(c, (.75f + .5f * g2) * limb);
        return mul(c, o->emit);
    }
    if (mat == 7) return V(0, 0, 0);
    if (o->emit > 0 && mat == 0) return mul(o->col, o->emit);
    if (mat == 8 || mat == 4) { float e = mat == 8 ? .06f : .03f, fq = mat == 8 ? 9.f : 14.f; // bump
        float h0 = vnoise(mul(p, fq)), hx = vnoise(add(mul(p, fq), V(e * fq, 0, 0))), hz = vnoise(add(mul(p, fq), V(0, 0, e * fq))), hy = vnoise(add(mul(p, fq), V(0, e * fq, 0)));
        n = nrm(sub(n, mul(V(hx - h0, hy - h0, hz - h0), mat == 8 ? .35f : .8f))); }
    float crh = 0;
    if (mat == 17) {
        float hgt[3]; float e = .05f;
        for (int q = 0; q < 3; q++) { float px = p.x + (q == 1 ? e : 0), pz = p.z + (q == 2 ? e : 0), h = 0;
            for (int sc = 0; sc < 2; sc++) { float cs = sc ? 2.2f : 7.f;
                int gx = (int)floorf(px / cs), gz = (int)floorf(pz / cs);
                for (int dx = -1; dx <= 1; dx++) for (int dz = -1; dz <= 1; dz++) {
                    float hh = hash3(gx + dx, 41 + sc, gz + dz); if (hh < .35f) continue;
                    float cx = (gx + dx + hash3(gx + dx, 3 + sc, gz + dz)) * cs, cz = (gz + dz + hash3(gx + dx, 5 + sc, gz + dz)) * cs;
                    float r = cs * (.15f + .3f * hash3(gx + dx, 7 + sc, gz + dz)); float dd = sqrtf((px - cx) * (px - cx) + (pz - cz) * (pz - cz)) / r;
                    if (dd < 1.6f) h += r * (dd < 1 ? .35f * (dd * dd - 1) : 0) + r * .12f * expf(-(dd - 1) * (dd - 1) / .04f);
                } }
            hgt[q] = h; }
        float gxh = (hgt[1] - hgt[0]) / e, gzh = (hgt[2] - hgt[0]) / e; crh = hgt[0];
        n = nrm(add(n, V(-gxh * .9f, 0, -gzh * .9f))); }
    v3 L = sub(LP, p); float ld = sqrtf(dot(L, L)); L = mul(L, 1 / ld);
    float wrap = (mat == 0 || mat == 4) && o->br < 3 ? .25f : mat == 15 ? .8f : 0.f;
    float dif = fmaxf((dot(n, L) + wrap) / (1 + wrap), 0);
    unsigned hs = (unsigned)(fabsf(p.x) * 7919.f) * 73856093u ^ (unsigned)(fabsf(p.y) * 6271.f) * 19349663u ^ (unsigned)(fabsf(p.z) * 4561.f) * 83492791u;
    #define RND(k) (((hs * (2654435761u + (k) * 40503u)) >> 8 & 0xffff) / 65535.f)
    v3 po = add(p, mul(n, 2e-3f + .002f * o->br));
    if (SHN > 0 && dif > 0 && skym < 4.5f && mat != 18 && mat != 19 && mat != 1) { float sh = 0; float sr = ld > 200 ? .025f : .12f;
        for (int k = 0; k < SHN; k++) { float a = RND(k) * 6.2832f, r_ = sqrtf(RND(k + 7)) * sr; v3 dd = nrm(add(L, add(mul(onb(L, 1, 0, 0), cosf(a) * r_), mul(onb(L, 0, 1, 0), sinf(a) * r_))));
            sh += occl(po, dd, ld); }
        dif *= sh / SHN; }
    float ao = 1;
    if (AON > 0) { float occ = 0; for (int k = 0; k < AON; k++) { float a = RND(k + 20) * 6.2832f, r2 = RND(k + 31); v3 dd = onb(n, cosf(a) * sqrtf(r2), sinf(a) * sqrtf(r2), sqrtf(1 - r2));
            occ += 1 - occl_ao(po, dd, AOD); } ao = 1 - .85f * occ / AON; }
    if (skym > 4.5f && skym < 6.5f) dif *= .55f + 1.1f * caustic(p) * sstep(-.2f, .6f, n.y);
    if (mat == 1 || mat == 10 || mat == 8) for (int j = 0; j < no; j++) if ((int)(ob[j].mat + .5f) == 9) { // ring shadows
        Obj *g = &ob[j]; v3 nn = V(g->m[1], g->m[4], g->m[7]); float dn = dot(L, nn); if (fabsf(dn) < 1e-4f) continue;
        float tt = dot(sub(g->c, p), nn) / dn; if (tt <= 0) continue;
        v3 q = sub(add(p, mul(L, tt)), g->c); float rr = sqrtf(dot(q, q)) / g->r.x;
        if (rr > g->aux && rr < 1) dif *= .18f + .3f * fbm(V(rr * 30, 0, 0), 3);
    }
    v3 base = o->col; float spec = .5f, shin = 60, cityk = 0;
    if (mat == 1 || mat == 10) { // earth; aux = freeze (1) or flood (10)
        float flood = mat == 10 ? o->aux : 0; float c = fbm(mul(lp, 2.2f), 6); float land = sstep(.54f + .09f * flood, .57f + .09f * flood, c);
        v3 oc = V(.02f, .12f, .42f), lc = mixv(V(.1f, .38f, .1f), V(.55f, .45f, .25f), sstep(.55f, .7f, c));
        float ice = sstep(.8f + .2f * flood, .9f + .2f * flood, fabsf(lp.y));
        base = mixv(mixv(oc, lc, land), V(.95f, .97f, 1), ice);
        float cl = sstep(.56f, .72f, fbm(add(mul(lp, 3.5f), V(T * .03f, 0, 0)), 5));
        float fr = mat == 1 ? o->aux : 0;  // frozen: everything turns to cracked ice and snow
        v3 icec = mixv(V(.62f, .78f, .92f), V(.95f, .97f, 1.f), sstep(.45f, .65f, c + .15f * fbm(mul(lp, 9.f), 3)));
        float front = sstep(fr * 1.25f - .25f, fr * 1.25f, 1 - fabsf(lp.y) * .9f + .1f * c) ; // freezes from the poles inward
        float fz = 1 - front; if (fr >= .999f) fz = 1;
        base = mixv(base, icec, fz);
        base = mixv(base, V(1, 1, 1), cl * .85f * (1 - fz * .6f));
        spec = (1 - land) * (1 - cl) * .6f * (1 - fz) + fz * .18f; shin = 90 + 60 * fz;
        cityk = land * (1 - cl) * (1 - fz) * sstep(.66f, .74f, fbm(mul(lp, 42.f), 3)) * .7f;
    } else if (mat == 5) { // mars from space
        float c = fbm(mul(lp, 2.4f), 6), dk = sstep(.5f, .62f, fbm(add(mul(lp, 1.6f), V(4, 1, 2)), 5));
        base = mixv(V(.72f, .33f, .16f), V(.36f, .17f, .1f), dk); base = mul(base, .8f + .45f * c);
        base = mixv(base, V(.95f, .93f, .9f), sstep(.86f, .92f, fabsf(lp.y) + .04f * c));
        float canyon = sstep(.025f, .0f, fabsf(lp.y + .1f + .08f * sinf(lp.x * 3)) ) * sstep(-.2f, .3f, lp.z);
        base = mixv(base, V(.25f, .11f, .07f), canyon * .8f); spec = .05f; shin = 20;
    } else if (mat == 18) { // jupiter bands + great red spot
        float w = fbm(mul(lp, 3.f), 5), y = lp.y + .06f * (w - .5f) + .02f * sinf(lp.x * 9 + lp.z * 5);
        float b = .5f + .5f * sinf(y * 19.f) * .8f + .2f * sinf(y * 43.f + 1.f);
        v3 lt = V(.93f, .87f, .76f), dk = V(.66f, .45f, .3f);
        base = mixv(lt, dk, sstep(.35f, .75f, b)); base = mul(base, .85f + .3f * fbm(mul(V(lp.x * 2.f, lp.y * 30.f, lp.z * 2.f), 1.f), 4));
        float sx = (lp.x - .25f) * .8f, sy = (lp.y + .35f) * 1.7f, sz = lp.z + .9f; float sp = sqrtf(sx * sx + sy * sy + sz * sz);
        base = mixv(base, mixv(V(.72f, .2f, .1f), V(.85f, .42f, .28f), sstep(.05f, .22f, sp)), sstep(.26f, .16f, sp + .04f * fbm(mul(lp, 20.f), 2)));
        spec = .03f; shin = 10;
    } else if (mat == 19) { // tinted gas giant bands, col = tint
        float w = fbm(mul(lp, 3.f), 5), y = lp.y + .07f * (w - .5f) + .015f * sinf(lp.x * 7 + lp.z * 4);
        float b = .5f + .35f * sinf(y * 15.f) + .15f * sinf(y * 41.f + 1.f);
        base = mul(o->col, .72f + .38f * b + .12f * (fbm(mul(V(lp.x * 2.f, lp.y * 28.f, lp.z * 2.f), 1.f), 3) - .5f)); spec = .03f; shin = 10;
    } else if (mat == 6) { // mars ground, world-space texture + haze
        float c = fbm(mul(p, .35f), 5), f = fbm(mul(p, 3.f), 3);
        base = mul(mixv(V(.58f, .24f, .1f), V(.34f, .14f, .07f), c), .7f + .45f * f); spec = .03f; shin = 10;
        float pebble = sstep(.7f, .78f, fbm(mul(p, 7.f), 2)); base = mixv(base, V(.3f, .15f, .09f), pebble * .7f);
    } else if (mat == 8) { // generic ground: col = tint; aux 1 = snow sparkle
        float c = fbm(mul(p, .3f), 5), f = fbm(mul(p, 2.5f), 3);
        base = mul(o->col, .72f + .35f * c + .2f * (f - .5f)); spec = o->aux > .5f && o->aux < 1.5f ? .25f : .03f; shin = 40;
        if (o->aux > 1.5f) { float cs = 14.f; float gx = floorf((p.x + .3f * p.z) / cs), gz = floorf((p.z - .3f * p.x) / cs);
            float hh = hash3((int)gx, 7, (int)gz); v3 pal[5] = {V(.28f, .45f, .16f), V(.42f, .52f, .2f), V(.62f, .55f, .28f), V(.22f, .36f, .14f), V(.5f, .42f, .25f)};
            base = mul(pal[(int)(hh * 4.99f)], .8f + .3f * c + .25f * (f - .5f));
            float fx = fabsf(fmodf((p.x + .3f * p.z) / cs + 1000.f, 1.f) - .5f), fz = fabsf(fmodf((p.z - .3f * p.x) / cs + 1000.f, 1.f) - .5f);
            float hedge = sstep(.47f, .495f, fmaxf(fx, fz)); base = mixv(base, V(.12f, .22f, .08f), hedge * .9f);
            if (hh > .55f && hh < .8f) base = mul(base, .9f + .12f * sinf((p.x + .3f * p.z) * 6.f)); }
    } else if (mat == 9) { // ring: banded ice and rock
        float rr = sqrtf(lp.x * lp.x + lp.z * lp.z);
        float b = fbm(V(rr * 30, 0, 0), 4), b2 = fbm(V(rr * 90, 3, 0), 3);
        base = mul(o->col, .45f + .75f * b + .25f * b2); spec = .2f; shin = 30;
    } else if (mat == 12) { // brick
        v3 an = V(fabsf(n.x), fabsf(n.y), fabsf(n.z)); float u_ = an.x > an.z ? p.z : p.x, v_ = p.y;
        float row = floorf(v_ / .075f); float uu = u_ / .23f + (fmodf(row, 2.f) == 0 ? .5f : 0); float bi = floorf(uu);
        float fu = uu - bi, fv = v_ / .075f - row; float mort = sstep(.06f, .02f, fminf(fu, 1 - fu) * 3.07f) + sstep(.12f, .04f, fminf(fv, 1 - fv));
        float tint = hash3((int)bi, (int)row, 3); base = mul(o->col, .78f + .35f * tint + .15f * (fbm(mul(p, 30.f), 2) - .5f));
        base = mixv(base, V(.62f, .6f, .55f), clampf(mort, 0, 1)); spec = .04f; shin = 10;
    } else if (mat == 13) { spec = 1.1f; shin = 120;
    } else if (mat == 14) { // slate tiles
        float row = floorf((p.y + p.z * .5f) / .12f); float uu = p.x / .3f + (fmodf(row, 2.f) == 0 ? .5f : 0);
        float fv = (p.y + p.z * .5f) / .12f - row, fu = uu - floorf(uu);
        base = mul(o->col, (.75f + .4f * hash3((int)floorf(uu), (int)row, 9)) * (1 - .45f * sstep(.12f, .0f, fv)) * (1 - .3f * sstep(.04f, .0f, fminf(fu, 1 - fu))));
        spec = .25f; shin = 40;
    } else if (mat == 17) { // lunar regolith
        float c = fbm(mul(p, .4f), 4), f = fbm(mul(p, 6.f), 3);
        base = mul(o->col, .7f + .35f * c + .25f * (f - .5f) + .6f * fmaxf(crh, 0));
        spec = .02f; shin = 8;
    } else if (mat == 16) { // sea water
        float w1 = fbm(V(p.x * .6f + T * .4f, T * .3f, p.z * .6f), 4), w2 = fbm(V(p.x * 2.1f - T * .6f, 2, p.z * 2.1f + T * .5f), 3);
        n = nrm(add(n, V((w1 - .5f) * .25f + (w2 - .5f) * .12f, 0, (w2 - .5f) * .25f)));
        base = o->col; spec = 2.0f; shin = 300;
    } else if (mat == 15) { // cloud
        float g = fbm(mul(p, .35f), 4); base = mul(V(1, 1, 1), .82f + .25f * g); spec = 0; shin = 1;
    } else if (mat == 3) { // ice block: translucent tinted, sharp spec
        spec = 1.2f; shin = 160;
    } else if (mat == 4) { // rocky/frozen shell with cracks
        float c = fbm(mul(lp, 5.f), 5); base = mul(o->col, .8f + .4f * c); spec = .4f;
    }
    v3 h = nrm(sub(L, rd)); float sp = powf(fmaxf(dot(n, h), 0), shin) * spec;
    float rim = powf(1 - fmaxf(-dot(n, rd), 0), 2.5f);
    v3 c = vm(base, add(mul(LC, dif), mul(AMB, ao)));
    c = add(c, add(mul(LC, sp * (dif > 0)), mul(add(mul(LC, .15f), AMB), rim * .9f)));
    if (cityk > 0) { float night = sstep(.05f, -.15f, dot(n, L)) ; float lum = (LC.x + LC.y + LC.z) / 3; night = fmaxf(night, sstep(.3f, .02f, lum));
        c = add(c, mul(V(1.6f, 1.1f, .5f), cityk * night * 1.4f)); }
    if (o->emit > 0) c = add(c, mul(o->col, o->emit));
    if ((mat == 3 || mat == 13 || mat == 16) && skym > 2.5f && skym < 4.5f) { if (mat == 16) base = base; v3 rr = sub(rd, mul(n, 2 * dot(rd, n)));
        float fr = .06f + .94f * powf(1 - fmaxf(-dot(n, rd), 0), 5); if (mat == 3) fr = fmaxf(fr, .35f); if (mat == 16) fr = .02f + .7f * powf(1 - fmaxf(-dot(n, rd), 0), 5);
        float occr = mat == 16 ? 1.f : occl(po, rr, 30.f); c = mixv(c, mul(earthsky(nrm(V(rr.x, fabsf(rr.y), rr.z))), .2f + .8f * occr), clampf(fr * (mat == 3 ? 1.f : mat == 16 ? 1.f : .7f), 0, 1)); }
    if (mat == 8 && skym > 2.5f && skym < 4.5f) { v3 dd = sub(p, CAM); float dist = sqrtf(dot(dd, dd)); float hz = 1 - expf(-dist * .005f);
        c = mixv(c, earthsky(nrm(V(rd.x, .03f, rd.z))), hz); }
    if (mat == 6 && skym > .5f) { v3 dd = sub(p, CAM); float dist = sqrtf(dot(dd, dd)); float hz = 1 - expf(-dist * (skym > 1.5f ? .012f : .014f + .1f * clampf((skym - 1) * 2, 0, 1)));
        c = mixv(c, marsky(nrm(V(rd.x, .02f, rd.z))), hz); }
    return c;
}
static v3 trace(v3 ro, v3 rd) {
    v3 x = ro, v = rd, acc = V(0, 0, 0); float trans = 1;
    float h2 = dot(cross(x, v), cross(x, v));
    for (int it = 0; it < 900; it++) {
        float r2 = dot(x, x), r = sqrtf(r2);
        if (bhOn && r < 1.0f) return acc;  // swallowed by the horizon
        float dt = bhOn ? clampf((r < 8 ? .05f : .12f) * r, .02f, 4.f) : 1e4f;
        // objects along this segment
        float best = dt, tt; v3 nn; int hid = -1;
        int near_ = 0;
        if (no) { v3 d0 = sub(x, GC); float tc = clampf(-dot(d0, v), 0, dt); v3 q = add(d0, mul(v, tc)); near_ = dot(q, q) <= GR * GR; }
        if (near_) for (int i = 0; i < no; i++) if (ob[i].fade > .003f && hit_obj(&ob[i], x, v, best, &tt, &nn)) { best = tt; hid = i; }
        if (hid >= 0) {
            v3 p = add(x, mul(v, best)); v3 n = nn; if (dot(n, v) > 0) n = mul(n, -1);
            v3 c = shade_obj(&ob[hid], p, n, v); float f = ob[hid].fade;
            if (gdepth < 0) { v3 d2 = sub(p, CAM); gdepth = sqrtf(dot(d2, d2)); }
            if (skym > 2.5f && skym < 4.5f && ob[hid].br < 60) { v3 dd = sub(p, CAM); float dist = sqrtf(dot(dd, dd)); c = mixv(c, earthsky(nrm(V(v.x, fmaxf(v.y, .02f), v.z))), 1 - expf(-dist * .0035f)); }
            if (skym > 4.5f) { v3 dd = sub(p, CAM); float dist = sqrtf(dot(dd, dd)); float dens = skym < 5.5f ? .045f : skym < 6.5f ? .11f : .16f;
                c = mixv(c, waterbg(nrm(V(v.x, v.y * .3f, v.z))), 1 - expf(-dist * dens)); }
            acc = add(acc, mul(c, trans * f)); trans *= 1 - f;
            if (trans < .01f) return acc;
            x = add(p, mul(v, 1e-3f)); continue;
        }
        v3 nx = add(x, mul(v, dt));
        if (bhOn && dbright > 0 && ((x.y > 0) != (nx.y > 0))) { // crossed the disk plane
            float f = x.y / (x.y - nx.y); v3 p = add(x, mul(sub(nx, x), f));
            float rr = sqrtf(p.x * p.x + p.z * p.z);
            if (rr > din && rr < dout) { float a; v3 dc = disk(p, v, &a); acc = add(acc, mul(dc, trans * a)); trans *= 1 - a; if (trans < .01f) return acc; }
        }
        if (bhOn) { // photon geodesic: a = -1.5 h^2 x / r^5
            v3 acl = mul(x, -1.5f * h2 / (r2 * r2 * r));
            v = add(v, mul(acl, dt)); v = nrm(v); // keep unit speed (good enough visually)
        }
        x = nx;
        if (!bhOn || (r > 30 && dot(x, v) > 0)) break;
    }
    return add(acc, mul(skym > 4.5f ? waterbg(v) : skym > 2.5f ? earthsky(v) : skym > .5f ? marsky(v) : sky(v), trans));
}
static unsigned char tone(float x) { x *= expo * .9f; x = (x * (2.51f * x + .03f)) / (x * (2.43f * x + .59f) + .14f); x = powf(clampf(x, 0, 1), 1 / 2.2f); return (unsigned char)(x * 255 + .5f); }
int main(int argc, char **argv) {
    W = atoi(argv[1]); H = atoi(argv[2]); ss = argc > 3 ? atoi(argv[3]) : 2; if (argc > 4) SHN = atoi(argv[4]); if (argc > 5) AON = atoi(argv[5]); if (argc > 6) DEPTH = atoi(argv[6]);
    unsigned char *buf = malloc((size_t)W * H * 3); unsigned short *dbuf = malloc((size_t)W * H * 2); build_sky();
    v3 cam, tgt; float fov, roll;
    while (scanf("%d %f %f %f %f %f %f %f %f %f %f %f %f %d %f %f %f %f %f %f %f %f %f %f", &no, &cam.x, &cam.y, &cam.z, &tgt.x, &tgt.y, &tgt.z, &fov, &roll, &din, &dout, &dbright, &T, &bhOn, &expo, &LP.x, &LP.y, &LP.z, &LC.x, &LC.y, &LC.z, &AMB.x, &AMB.y, &AMB.z) == 24) {
        if (scanf("%f %f %f %f", &skym, &SD.x, &SD.y, &SD.z) != 4) return 1; CAM = cam; SD = nrm(SD);
        for (int i = 0; i < no; i++) {
            Obj *o = &ob[i];
            if (scanf("%f %f %f %f %f %f", &o->c.x, &o->c.y, &o->c.z, &o->r.x, &o->r.y, &o->r.z) != 6) return 1;
            for (int k = 0; k < 9; k++) if (scanf("%f", &o->m[k]) != 1) return 1;
            if (scanf("%f %f %f %f %f %f %f", &o->col.x, &o->col.y, &o->col.z, &o->emit, &o->fade, &o->mat, &o->aux) != 7) return 1;
            o->br = o->mat > 99.5f ? sqrtf(dot(o->r, o->r)) * 1.01f : fmaxf(o->r.x, fmaxf(o->r.y, o->r.z)) * 1.01f;
        }
        { // AO grid
            v3 mn = V(1e9f, 1e9f, 1e9f), mx = V(-1e9f, -1e9f, -1e9f); int any = 0;
            for (int i = 0; i < no; i++) { if (!cand(i)) continue; any = 1; Obj *g = &ob[i];
                mn = V(fminf(mn.x, g->c.x - g->br), fminf(mn.y, g->c.y - g->br), fminf(mn.z, g->c.z - g->br));
                mx = V(fmaxf(mx.x, g->c.x + g->br), fmaxf(mx.y, g->c.y + g->br), fmaxf(mx.z, g->c.z + g->br)); }
            if (!any) { mn = V(0, 0, 0); mx = V(1, 1, 1); }
            mn = sub(mn, V(AOD, AOD, AOD)); mx = add(mx, V(AOD, AOD, AOD));
            v3 lo = sub(cam, V(70, 70, 70)), hi = add(cam, V(70, 70, 70));
            mn = V(fmaxf(mn.x, lo.x), fmaxf(mn.y, lo.y), fmaxf(mn.z, lo.z)); mx = V(fminf(mx.x, hi.x), fminf(mx.y, hi.y), fminf(mx.z, hi.z));
            GCS = 2.0f; GMIN = mn;
            GX = (int)ceilf((mx.x - mn.x) / GCS) + 1; GY = (int)ceilf((mx.y - mn.y) / GCS) + 1; GZ = (int)ceilf((mx.z - mn.z) / GCS) + 1;
            if (GX < 1) GX = 1; if (GY < 1) GY = 1; if (GZ < 1) GZ = 1;
            int nc = GX * GY * GZ; if (nc > 2000000) { GCS = 4.f; GX = GX / 2 + 1; GY = GY / 2 + 1; GZ = GZ / 2 + 1; nc = GX * GY * GZ; }
            if (nc + 1 > gncell) { gstart = realloc(gstart, sizeof(int) * (nc + 1)); gncell = nc + 1; }
            memset(gstart, 0, sizeof(int) * (nc + 1));
            for (int pass = 0; pass < 2; pass++) {
                if (pass == 1) { int s_ = 0; for (int k = 0; k <= nc; k++) { int cnt = gstart[k]; gstart[k] = s_; s_ += cnt; } if (s_ > gcap) { glist = realloc(glist, sizeof(int) * (s_ + 1)); gcap = s_; } }
                int *fill = pass == 1 ? calloc(nc, sizeof(int)) : 0;
                for (int i = 0; i < no; i++) { if (!cand(i)) continue; Obj *g = &ob[i]; float e = g->br + AOD;
                    int x0 = (int)floorf((g->c.x - e - GMIN.x) / GCS), x1 = (int)floorf((g->c.x + e - GMIN.x) / GCS);
                    int y0 = (int)floorf((g->c.y - e - GMIN.y) / GCS), y1 = (int)floorf((g->c.y + e - GMIN.y) / GCS);
                    int z0 = (int)floorf((g->c.z - e - GMIN.z) / GCS), z1 = (int)floorf((g->c.z + e - GMIN.z) / GCS);
                    for (int zz = z0 < 0 ? 0 : z0; zz <= z1 && zz < GZ; zz++) for (int yy = y0 < 0 ? 0 : y0; yy <= y1 && yy < GY; yy++) for (int xx = x0 < 0 ? 0 : x0; xx <= x1 && xx < GX; xx++) {
                        int cell = (zz * GY + yy) * GX + xx; if (pass == 0) gstart[cell]++; else glist[gstart[cell] + fill[cell]++] = i; } }
                if (fill) free(fill);
            }
        }
        GC = V(0, 0, 0); for (int i = 0; i < no; i++) GC = add(GC, ob[i].c); if (no) GC = mul(GC, 1.f / no);
        GR = 0; for (int i = 0; i < no; i++) { v3 dd = sub(ob[i].c, GC); GR = fmaxf(GR, sqrtf(dot(dd, dd)) + ob[i].br); }
        v3 fw = nrm(sub(tgt, cam)), rt0 = nrm(cross(V(0, 1, 0), fw)), up0 = cross(fw, rt0);
        v3 rt = add(mul(rt0, cosf(roll)), mul(up0, sinf(roll))), up = cross(fw, rt);
        float th = tanf(fov * .5f * 3.14159f / 180);
        #pragma omp parallel for schedule(dynamic, 4)
        for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
            v3 acc = V(0, 0, 0);
            for (int sy = 0; sy < ss; sy++) for (int sx = 0; sx < ss; sx++) {
                float u = ((x + (sx + .5f) / ss) / W * 2 - 1) * th * W / H, vv = (1 - (y + (sy + .5f) / ss) / H * 2) * th;
                gdepth = -1; acc = add(acc, trace(cam, nrm(add(fw, add(mul(rt, u), mul(up, vv))))));
                if (sx == 0 && sy == 0) dbuf[(size_t)y * W + x] = gdepth < 0 ? 65535 : (unsigned short)fminf(gdepth * 50.f, 65534.f);
            }
            acc = mul(acc, 1.f / (ss * ss)); unsigned char *q = buf + ((size_t)y * W + x) * 3;
            q[0] = tone(acc.x); q[1] = tone(acc.y); q[2] = tone(acc.z);
        }
        fwrite(buf, 1, (size_t)W * H * 3, stdout); if (DEPTH) fwrite(dbuf, 2, (size_t)W * H, stdout); fflush(stdout);
    }
    return 0;
}
