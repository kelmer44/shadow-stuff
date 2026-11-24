
int __cdecl16far FUN_1cc6_0766(undefined4 param_1,int param_2,undefined2 param_3)

{
  int iVar1;
  undefined2 uVar2;
  undefined2 uStack_4;
  
  uStack_4 = 0;
  uVar2 = (undefined2)((ulong)param_1 >> 0x10);
  iVar1 = (int)param_1;
  *(undefined1 *)(iVar1 + 0x17) = (char)((uint)param_3 >> 8);
  *(undefined1 *)(iVar1 + 0x18) = (undefined1)param_3;
  if ((param_2 == 0) && (*(char *)(iVar1 + 0x17) == '\x04')) {
    uStack_4 = FUN_168f_1480((int)*(char *)((uint)*(byte *)(iVar1 + 0x18) * 8 + 0x3091),
                             (int)*(char *)((uint)*(byte *)(iVar1 + 0x18) * 8 + 0x3092));
  }
  if (uStack_4 == 0) {
    FUN_168f_10b7(iVar1,uVar2,0);
    FUN_168f_120d(iVar1,uVar2);
  }
  return uStack_4;
}

