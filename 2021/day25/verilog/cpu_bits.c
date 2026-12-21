// 2021 Day 25 on a CPU, bit-parallel: each row is three 64-bit words (139 bits),
// using the same logic as cucumbers.v, so one instruction moves 64 cells.
//
//     gcc -O3 -march=native -o cpu_bits cpu_bits.c
//     ./cpu_bits ../input.txt       (58 steps for ../test.txt)
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#define N 3
#define MAXH 160
typedef struct { uint64_t w[N]; } row;
static row E[MAXH], S[MAXH], Ego[MAXH], En[MAXH], Sgo[MAXH], Sn[MAXH];
static int W, H;
static row mask;
static inline row rot_down(row x) {  // bit c <- bit c+1 (wrapping at W)
    row y; int top = W - 1;
    uint64_t b0 = x.w[0] & 1;
    for (int i = 0; i < N; i++) y.w[i] = (x.w[i] >> 1) | (i + 1 < N ? x.w[i + 1] << 63 : 0);
    y.w[top / 64] |= b0 << (top % 64);
    for (int i = 0; i < N; i++) y.w[i] &= mask.w[i];
    return y;
}
static inline row rot_up(row x) {  // bit c <- bit c-1 (wrapping at W)
    row y; int top = W - 1;
    uint64_t bt = (x.w[top / 64] >> (top % 64)) & 1;
    for (int i = N - 1; i >= 0; i--) y.w[i] = (x.w[i] << 1) | (i ? x.w[i - 1] >> 63 : 0);
    y.w[0] |= bt;
    for (int i = 0; i < N; i++) y.w[i] &= mask.w[i];
    return y;
}
int main(int argc, char **argv) {
    FILE *f = fopen(argc > 1 ? argv[1] : "../input.txt", "r");
    if (!f) { perror("input"); return 1; } char line[512];
    while (fgets(line, sizeof line, f)) {
        int L = strcspn(line, "\r\n"); if (!L) continue; W = L;
        for (int c = 0; c < L; c++) {
            if (line[c] == '>') E[H].w[c / 64] |= 1ULL << (c % 64);
            if (line[c] == 'v') S[H].w[c / 64] |= 1ULL << (c % 64);
        }
        H++;
    }
    for (int c = 0; c < W; c++) mask.w[c / 64] |= 1ULL << (c % 64);
    struct timespec a, b; timespec_get(&a, TIME_UTC);
    int step = 0;
    for (;;) {
        step++; uint64_t any = 0;
        for (int r = 0; r < H; r++) {
            row empty; for (int i = 0; i < N; i++) empty.w[i] = ~(E[r].w[i] | S[r].w[i]) & mask.w[i];
            row er = rot_down(empty);
            for (int i = 0; i < N; i++) { Ego[r].w[i] = E[r].w[i] & er.w[i]; any |= Ego[r].w[i]; }
            row up = rot_up(Ego[r]);
            for (int i = 0; i < N; i++) En[r].w[i] = (E[r].w[i] & ~Ego[r].w[i]) | up.w[i];
        }
        for (int r = 0; r < H; r++) {
            int d = (r + 1) % H;
            for (int i = 0; i < N; i++) { Sgo[r].w[i] = S[r].w[i] & ~(En[d].w[i] | S[d].w[i]) & mask.w[i]; any |= Sgo[r].w[i]; }
        }
        if (!any) break;
        for (int r = 0; r < H; r++) {
            int u = (r + H - 1) % H;
            for (int i = 0; i < N; i++) Sn[r].w[i] = (S[r].w[i] & ~Sgo[r].w[i]) | Sgo[u].w[i];
        }
        memcpy(E, En, sizeof(row) * H); memcpy(S, Sn, sizeof(row) * H);
    }
    timespec_get(&b, TIME_UTC);
    printf("bit-parallel C: %d steps in %.3f ms\n", step, (b.tv_sec - a.tv_sec) * 1e3 + (b.tv_nsec - a.tv_nsec) / 1e6);
}
