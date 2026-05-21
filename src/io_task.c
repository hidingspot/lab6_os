#include <stdio.h>
#include <stdlib.h>
#include <errno.h>

/*
 * I/O-bound task for OS Lab 6.
 * The file format is:
 *   first number: count of source integers
 *   then count integers
 * The program reads one source integer, multiplies it by 2, immediately appends
 * the result to the end of the same file, then returns to the next source value.
 * This deliberately avoids reading the whole file into memory.
 */
int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "Usage: %s <file>\n", argv[0]);
        return 1;
    }

    FILE *fp = fopen(argv[1], "r+");
    if (!fp) {
        perror("fopen");
        return 1;
    }

    long count = 0;
    if (fscanf(fp, "%ld", &count) != 1 || count <= 0) {
        fprintf(stderr, "Invalid file format: expected positive count\n");
        fclose(fp);
        return 1;
    }

    for (long i = 0; i < count; ++i) {
        long value = 0;
        if (fscanf(fp, "%ld", &value) != 1) {
            fprintf(stderr, "Unexpected EOF or invalid number at index %ld\n", i);
            fclose(fp);
            return 1;
        }

        long read_pos = ftell(fp);
        if (read_pos < 0) {
            perror("ftell");
            fclose(fp);
            return 1;
        }

        if (fseek(fp, 0, SEEK_END) != 0) {
            perror("fseek end");
            fclose(fp);
            return 1;
        }
        fprintf(fp, " %ld", value * 2);
        fflush(fp);

        if (fseek(fp, read_pos, SEEK_SET) != 0) {
            perror("fseek back");
            fclose(fp);
            return 1;
        }
    }

    fclose(fp);
    return 0;
}
