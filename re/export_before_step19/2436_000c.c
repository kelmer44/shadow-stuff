
undefined2 __cdecl16far
FUN_2436_000c(undefined2 param_1,undefined2 param_2,int param_3,undefined2 param_4,
             undefined2 param_5)

{
  int in_DX;
  int iVar1;
  undefined2 *puVar2;
  undefined2 uVar3;
  undefined4 uVar4;
  undefined2 local_1ec [25];
  int iStack_1ba;
  int iStack_1b8;
  int iStack_1b6;
  int iStack_1b4;
  undefined2 local_1b2;
  undefined2 uStack_1b0;
  int iStack_1ae;
  int iStack_1ac;
  undefined2 local_1aa;
  undefined2 uStack_1a8;
  undefined2 uStack_1a6;
  undefined2 uStack_1a4;
  char cStack_1a2;
  undefined1 uStack_1a1;
  undefined2 uStack_1a0;
  undefined4 uStack_19e;
  int iStack_19a;
  int iStack_198;
  int local_196;
  int iStack_194;
  undefined1 local_192 [396];
  undefined4 uStack_6;
  
  FUN_23c7_0001(local_1ec);
  iStack_1ae = FUN_2315_0031(local_1ec);
  if (in_DX != 0 || iStack_1ae != 0) {
    iStack_1ac = in_DX;
    FUN_2315_0006(iStack_1ae,in_DX,(param_3 + 1) * 4,0,0xffff,0xffff);
    FUN_2315_0191(iStack_1ae,iStack_1ac,&local_1b2);
    FUN_2315_0006(iStack_1ae,iStack_1ac,local_1b2,uStack_1b0,0xffff,0xffff);
    FUN_2315_0191(iStack_1ae,iStack_1ac,&local_196);
    if (local_196 != 0 || iStack_194 != 0) {
      FUN_2315_0191(iStack_1ae,iStack_1ac,local_192);
    }
    FUN_2315_0191(iStack_1ae,iStack_1ac,&local_1aa);
    FUN_2315_0006(iStack_1ae,iStack_1ac,uStack_1a0,0,0,0);
    iVar1 = -1;
    uVar3 = FUN_238f_000a(0xffff,0xffff);
    iStack_19a = FUN_238f_000a(uVar3,iVar1);
    iStack_198 = iVar1;
    if (iVar1 == 0 && iStack_19a == 0) {
      FUN_2315_022d(iStack_1ae,iStack_1ac);
      return 0;
    }
    if (cStack_1a2 == '\0') {
      FUN_2315_0191(iStack_1ae,iStack_1ac,param_4,param_5,local_1aa,uStack_1a8);
      FUN_238f_0067(iStack_19a,iStack_198);
    }
    else if (cStack_1a2 == '\x01') {
      uStack_19e = FUN_1000_0395(0x238f);
      FUN_2315_0191(iStack_1ae,iStack_1ac,uStack_19e,local_1aa,uStack_1a8);
      FUN_2315_022d(iStack_1ae,iStack_1ac);
      FUN_23dc_0318(uStack_1a1,uStack_19e,param_4,param_5,uStack_1a6,uStack_1a4,iStack_19a,
                    iStack_198);
      FUN_238f_0067(iStack_19a,iStack_198);
    }
    FUN_2315_022d(iStack_1ae,iStack_1ac);
  }
  if (local_196 != 0 || iStack_194 != 0) {
    iStack_1b4 = FUN_1000_0531();
    for (iStack_1ba = 0; iStack_1ba < iStack_1b4; iStack_1ba = iStack_1ba + 1) {
      FUN_1000_0395(0x1000);
      local_1ec[0] = 0x1000;
      uStack_6 = FUN_1000_03c2();
      iStack_1b6 = FUN_1000_0531();
      for (iStack_1b8 = 0; iStack_1b8 < iStack_1b6; iStack_1b8 = iStack_1b8 + 1) {
        uVar4 = FUN_1000_0395(0x1000);
        uVar3 = (undefined2)((ulong)uStack_6 >> 0x10);
        puVar2 = (undefined2 *)((int)uStack_6 + iStack_1b8 * 4);
        puVar2[1] = (int)((ulong)uVar4 >> 0x10);
        *puVar2 = (int)uVar4;
      }
    }
  }
  return 1;
}

