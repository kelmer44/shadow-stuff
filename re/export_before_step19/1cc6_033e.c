
int __cdecl16far FUN_1cc6_033e(int *param_1,int param_2)

{
  int iVar1;
  int *piVar2;
  undefined2 uVar3;
  int iStack_10;
  int iStack_e;
  int iStack_a;
  
  iStack_10 = 0;
  uVar3 = (undefined2)((ulong)param_1 >> 0x10);
  piVar2 = (int *)param_1;
  iStack_e = *param_1;
  iVar1 = piVar2[1];
  iStack_a = piVar2[2];
  if (iStack_e < 0) {
    iStack_e = 0;
  }
  if (0x13f < iStack_a) {
    iStack_a = 0x13f;
  }
  if (param_2 == 1) {
    if (((int)(uint)*(byte *)(iStack_e + 0x339e) < iVar1) &&
       ((int)(uint)*(byte *)(iStack_a + 0x339e) < iVar1)) goto LAB_1cc6_03dd;
  }
  else if (param_2 == 2) {
    if (((int)(uint)*(byte *)(iStack_a + 0x339e) < iVar1) && (iStack_a != 0x13f))
    goto LAB_1cc6_03dd;
  }
  else if ((param_2 != 4) || (((int)(uint)*(byte *)(iStack_e + 0x339e) < iVar1 && (iStack_e != 0))))
  goto LAB_1cc6_03dd;
  iStack_10 = 1;
LAB_1cc6_03dd:
  if (199 < piVar2[3]) {
    iStack_10 = 2;
  }
  return iStack_10 << 8;
}

