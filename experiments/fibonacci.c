#include <stdio.h>
#include <time.h>

int fib(int n) {
  if (n == 0)
    return 0;
  else if (n == 1)
    return 1;
  else
    return fib(n - 2) + fib(n - 1);
}

int main() {
  clock_t start = clock();
  int fib100 = fib(100);
  clock_t end = clock();
  double time_taken = ((double)(end - start)) / CLOCKS_PER_SEC;
  printf("100 fib num is %d and took %f", fib100, time_taken);
  return 0;
}
