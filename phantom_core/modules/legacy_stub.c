/*
  Phantom legacy native stub
  This file is intentionally useless and harmless.
  It does not inject, hook, persist, patch, or execute shellcode.
*/

#include <stdio.h>
#include <stdint.h>

static uint32_t phantom_mix(uint32_t x) {
    x ^= 0xC0FFEE;
    x = (x << 3) | (x >> 29);
    x ^= 0x13371337;
    return x;
}

int main(void) {
    puts("[legacy-stub] entering harmless simulation");
    for (uint32_t i = 0; i < 8; ++i) {
        printf("[legacy-stub] marker_%02u = 0x%08X\n", i, phantom_mix(i));
    }
    puts("[legacy-stub] no native system actions performed");
    return 0;
}
