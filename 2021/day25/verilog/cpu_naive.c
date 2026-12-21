// 2021 Day 25 on a CPU, cell by cell: the way most people would write it in C.
// Used as a CPU baseline for the FPGA design in cucumbers.v.
//
//     gcc -O3 -march=native -o cpu_naive cpu_naive.c
//     ./cpu_naive ../input.txt      (58 steps for ../test.txt)
#include <stdio.h>
#include <string.h>
#include <time.h>
#define MAXW 160
#define MAXH 160
static char g[MAXH][MAXW], n[MAXH][MAXW];
int W, H;
int main(int argc, char **argv) {
    FILE *f = fopen(argc > 1 ? argv[1] : "../input.txt", "r");
    if (!f) { perror("input"); return 1; } char line[512];
    while (fgets(line, sizeof line, f)) { int L = strcspn(line, "\r\n"); if (!L) continue; W = L; memcpy(g[H++], line, L); }
    struct timespec a, b; timespec_get(&a, TIME_UTC);
    int step = 0, moved = 1;
    while (moved) {
        step++; moved = 0;
        memcpy(n, g, sizeof g);
        for (int r = 0; r < H; r++) for (int c = 0; c < W; c++)
            if (g[r][c] == '>' && g[r][(c + 1) % W] == '.') { n[r][c] = '.'; n[r][(c + 1) % W] = '>'; moved = 1; }
        memcpy(g, n, sizeof g);
        for (int r = 0; r < H; r++) for (int c = 0; c < W; c++)
            if (g[r][c] == 'v' && g[(r + 1) % H][c] == '.') { n[r][c] = '.'; n[(r + 1) % H][c] = 'v'; moved = 1; }
        memcpy(g, n, sizeof g);
    }
    timespec_get(&b, TIME_UTC);
    printf("naive C: %d steps in %.3f ms\n", step, (b.tv_sec - a.tv_sec) * 1e3 + (b.tv_nsec - a.tv_nsec) / 1e6);
}
