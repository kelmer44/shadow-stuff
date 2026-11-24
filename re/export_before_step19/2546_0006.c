
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2546_0006(void)

{
  code *pcVar1;
  int iVar2;
  int iVar3;
  int *piVar4;
  undefined2 unaff_SS;
  
  pcVar1 = (code *)swi(0x10);
  DAT_1fc3_03d4 = (*pcVar1)();
  DAT_27c4_5a22 = 5;
  DAT_27c4_5a24 = 0x2000;
  DAT_27c4_5a26 = 5;
  DAT_27c4_5a28 = 0x2000;
  uRam00000090 = 0xb7;
  uRam00000092 = 0x2000;
  _DAT_27c4_5a2e = CONCAT22(uRam0000025e,iRam0000025c);
  DAT_27c4_5a0a = 0;
  DAT_27c4_5a20 = (uint)*(byte *)(iRam0000025c + 9);
  DAT_27c4_5a12 = (uint)(*(int *)(iRam0000025c + 10) != -1);
  if (*(int *)(iRam0000025c + 0x16) != -1) {
    DAT_27c4_5a12 = DAT_27c4_5a12 | 2;
  }
  pcVar1 = (code *)swi(0x10);
  (*pcVar1)();
  ((char *)s__d_de_Kb_hallado_27c4_018f + 3)[0] = '\0';
  ((char *)s__d_de_Kb_hallado_27c4_018f + 3)[1] = '\0';
  ((char *)s__d_de_Kb_hallado_27c4_018f + 5)[0] = -0x39;
  ((char *)s__d_de_Kb_hallado_27c4_018f + 5)[1] = '\0';
  ((char *)s__d_de_Kb_hallado_27c4_018f + 7)[0] = '\0';
  ((char *)s__d_de_Kb_hallado_27c4_018f + 7)[1] = '\0';
  ((char *)s__d_de_Kb_hallado_27c4_018f + 9)[0] = '?';
  ((char *)s__d_de_Kb_hallado_27c4_018f + 9)[1] = '\x01';
  piVar4 = (int *)0x0;
  iVar2 = 0;
  iVar3 = 200;
  do {
    *piVar4 = iVar2;
    piVar4 = piVar4 + 1;
    iVar2 = iVar2 + 0x140;
    iVar3 = iVar3 + -1;
  } while (iVar3 != 0);
  return;
}

