
int __cdecl16far FUN_1ecd_000a(undefined2 param_1,undefined2 param_2,int param_3)

{
  int in_DX;
  uint uVar1;
  undefined2 *puVar2;
  undefined2 uVar3;
  undefined4 uVar4;
  undefined2 local_1f4 [25];
  int iStack_1c2;
  int iStack_1c0;
  int iStack_1be;
  int iStack_1bc;
  undefined2 local_1ba;
  undefined2 uStack_1b8;
  int iStack_1b6;
  int iStack_1b4;
  undefined2 local_1b2;
  undefined2 uStack_1b0;
  uint uStack_1ae;
  int iStack_1ac;
  char cStack_1aa;
  undefined1 uStack_1a9;
  undefined2 uStack_1a8;
  undefined4 uStack_1a6;
  int iStack_1a2;
  uint uStack_1a0;
  int local_19e;
  int iStack_19c;
  undefined1 local_19a [396];
  undefined4 uStack_e;
  uint uStack_a;
  uint uStack_8;
  uint uStack_6;
  uint uStack_4;
  
  FUN_23c7_0001(local_1f4);
  iStack_1b6 = FUN_2315_0031(local_1f4);
  if (in_DX == 0 && iStack_1b6 == 0) {
LAB_1ecd_029c:
    if (local_19e != 0 || iStack_19c != 0) {
      iStack_1bc = FUN_1000_0531();
      for (iStack_1c2 = 0; iStack_1c2 < iStack_1bc; iStack_1c2 = iStack_1c2 + 1) {
        FUN_1000_0395(0x1000);
        local_1f4[0] = 0x1000;
        uStack_e = FUN_1000_03c2();
        iStack_1be = FUN_1000_0531();
        for (iStack_1c0 = 0; iStack_1c0 < iStack_1be; iStack_1c0 = iStack_1c0 + 1) {
          uVar4 = FUN_1000_0395(0x1000);
          uVar3 = (undefined2)((ulong)uStack_e >> 0x10);
          puVar2 = (undefined2 *)((int)uStack_e + iStack_1c0 * 4);
          puVar2[1] = (int)((ulong)uVar4 >> 0x10);
          *puVar2 = (int)uVar4;
        }
      }
    }
  }
  else {
    iStack_1b4 = in_DX;
    FUN_2315_0006(iStack_1b6,in_DX,(param_3 + 1) * 4,0,0xffff,0xffff);
    FUN_2315_0191(iStack_1b6,iStack_1b4,&local_1ba);
    FUN_2315_0006(iStack_1b6,iStack_1b4,local_1ba,uStack_1b8,0xffff,0xffff);
    FUN_2315_0191(iStack_1b6,iStack_1b4,&local_19e);
    if (local_19e != 0 || iStack_19c != 0) {
      FUN_2315_0191(iStack_1b6,iStack_1b4,local_19a);
    }
    FUN_2315_0191(iStack_1b6,iStack_1b4,&local_1b2);
    FUN_2315_0006(iStack_1b6,iStack_1b4,uStack_1a8,0,0,0);
    uVar1 = 0xffff;
    uStack_a = FUN_238f_000a(0xffff,0xffff);
    uStack_6 = uStack_1ae + 0x10cc;
    uStack_4 = iStack_1ac + (uint)(0xef33 < uStack_1ae);
    uStack_8 = uVar1;
    if ((uStack_4 <= uVar1) && ((uVar1 != uStack_4 || (uStack_6 <= uStack_a)))) {
      iStack_1a2 = FUN_238f_000a(uStack_a,uVar1);
      uStack_1a0 = uVar1;
      if (uVar1 != 0 || iStack_1a2 != 0) {
        if (cStack_1aa == '\0') {
          FUN_2315_0191(iStack_1b6,iStack_1b4,iStack_1a2,uVar1,local_1b2,uStack_1b0);
LAB_1ecd_0274:
          FUN_238f_007f(iStack_1a2,uStack_1a0,uStack_1ae,iStack_1ac);
        }
        else if (cStack_1aa == '\x01') {
          uStack_1a6 = FUN_1000_0395(0x238f);
          FUN_2315_0191(iStack_1b6,iStack_1b4,uStack_1a6,local_1b2,uStack_1b0);
          FUN_2315_022d(iStack_1b6,iStack_1b4);
          FUN_1000_0395(0x2315);
          uVar4 = FUN_1000_0395(0x1000);
          FUN_23dc_0318(uStack_1a9,uStack_1a6,iStack_1a2,uStack_1a0,uStack_1ae,iStack_1ac,uVar4);
          goto LAB_1ecd_0274;
        }
        FUN_2315_022d(iStack_1b6,iStack_1b4);
        goto LAB_1ecd_029c;
      }
    }
    FUN_2315_022d(iStack_1b6,iStack_1b4);
    iStack_1a2 = 0;
  }
  return iStack_1a2;
}

