
int __cdecl16far FUN_168f_1b29(int param_1,int param_2)

{
  int iVar1;
  undefined2 uVar2;
  undefined4 uStack_c;
  uint uStack_8;
  int iStack_4;
  
  uStack_c = (int *)0x27c441aa;
  for (uStack_8 = 0; uStack_8 < DAT_27c4_2e04; uStack_8 = uStack_8 + 1) {
    uVar2 = (undefined2)((ulong)uStack_c >> 0x10);
    iVar1 = *uStack_c;
    iStack_4 = ((int *)uStack_c)[1];
    uStack_c = (int *)CONCAT22(uVar2,(int *)uStack_c + 2);
    if ((param_1 < iVar1) && (param_2 <= iStack_4)) break;
  }
  if (0xc6 < iStack_4) {
    iStack_4 = 0xbe;
  }
  return iStack_4;
}

