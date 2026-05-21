CC=gcc
CFLAGS=-O2 -Wall -Wextra

all: cpu_task io_task

cpu_task: cpu_task.c
	$(CC) $(CFLAGS) cpu_task.c -lm -o ../cpu_task

io_task: io_task.c
	$(CC) $(CFLAGS) io_task.c -o ../io_task

clean:
	rm -f ../cpu_task ../io_task
