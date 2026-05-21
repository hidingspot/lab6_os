#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

/*
 * CPU-bound task for OS Lab 6.
 * Performs many floating point operations with minimal I/O.
 * Arguments:
 *   argv[1] - numeric parameter/seed, different for each task instance
 *   argv[2] - number of iterations, choose so one run takes about 2-3 seconds
 */
int main(int argc, char **argv) {
    int seed = 1;
    uint64_t iterations = 80000000ULL;

    if (argc >= 2) seed = atoi(argv[1]);
    if (argc >= 3) iterations = strtoull(argv[2], NULL, 10);

    volatile double result = 0.0;
    double x = 0.000001 * (double)(seed + 1);

    for (uint64_t i = 1; i <= iterations; ++i) {
        double a = x + (double)i * 0.0000001;
        result += sin(a) * cos(a / (seed + 1.0)) + sqrt(a + 1.0);
        if ((i & 1023ULL) == 0) {
            result = fmod(result, 1000000.0);
        }
    }

    /* Print one numeric value so the compiler cannot remove calculations. */
    printf("%.10f\n", result);
    return 0;
}
