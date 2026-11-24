
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2004_01f9(void)

{
  char *pcVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  char *pcVar5;
  undefined2 uVar6;
  
  uVar6 = (undefined2)((ulong)_DAT_27c4_5e82 >> 0x10);
  pcVar5 = (char *)((int)_DAT_27c4_5e82 + -0x2901);
  iVar4 = 0x56;
  iVar3 = 0xff;
  do {
    iVar2 = 0x280;
    do {
      pcVar1 = pcVar5;
      pcVar5 = pcVar5 + -1;
      if (*pcVar1 == '\x0f') {
        do {
          pcVar5[1] = (char)iVar3;
          do {
            iVar2 = iVar2 + -1;
            if (iVar2 == 0) {
              if (iVar3 != 0xe0) {
                iVar3 = iVar3 + -1;
              }
              iVar4 = iVar4 + -1;
              if (iVar4 == 0) {
                return;
              }
              iVar2 = 0x280;
            }
            pcVar1 = pcVar5;
            pcVar5 = pcVar5 + -1;
          } while (*pcVar1 != '\x0f');
        } while( true );
      }
      iVar2 = iVar2 + -1;
    } while (iVar2 != 0);
    iVar4 = iVar4 + -1;
    if (iVar4 == 0) {
      return;
    }
  } while( true );
}

