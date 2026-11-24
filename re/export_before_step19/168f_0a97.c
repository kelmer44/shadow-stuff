
int __cdecl16far FUN_168f_0a97(int param_1,int param_2,undefined2 param_3,undefined2 param_4)

{
  undefined2 uVar1;
  uint uVar2;
  undefined2 in_DX;
  uint local_1a;
  int iStack_18;
  uint local_16;
  int iStack_14;
  uint local_12;
  int iStack_10;
  uint local_e;
  int iStack_c;
  undefined2 uStack_a;
  undefined2 uStack_8;
  int iStack_6;
  int iStack_4;
  
  uStack_a = FUN_2315_0031(DAT_27c4_423a,DAT_27c4_423c,0x3ed);
  param_1 = param_1 >> 0xf;
  uStack_8 = in_DX;
  uVar1 = FUN_1000_0512(0xffff,0xffff);
  FUN_2315_0006(uStack_a,uStack_8,uVar1,param_1);
  FUN_2315_0191(uStack_a,uStack_8,&local_1a);
  FUN_2315_0006(uStack_a,uStack_8,local_1a,iStack_18,0xffff,0xffff);
  FUN_2315_0191(uStack_a,uStack_8,&local_16);
  uVar2 = param_2 * 4;
  FUN_2315_0006(uStack_a,uStack_8,uVar2 + local_1a,
                ((int)uVar2 >> 0xf) + iStack_18 + (uint)CARRY2(uVar2,local_1a),0xffff,0xffff);
  FUN_2315_0191(uStack_a,uStack_8,&local_12);
  FUN_2315_0191(uStack_a,uStack_8,&local_e);
  FUN_2315_0006(uStack_a,uStack_8,local_1a + local_12,
                iStack_18 + iStack_10 + (uint)CARRY2(local_1a,local_12),0xffff,0xffff);
  iStack_6 = (local_e - local_12) + 1;
  iStack_4 = ((iStack_c - iStack_10) - (uint)(local_e < local_12)) +
             (uint)(0xfffe < local_e - local_12);
  FUN_2315_0191(uStack_a,uStack_8,param_3,param_4,iStack_6,iStack_4);
  FUN_2315_022d(uStack_a,uStack_8);
  FUN_168f_09d2(param_3,param_4,iStack_6,iStack_4,local_12 - local_16,
                (iStack_10 - iStack_14) - (uint)(local_12 < local_16));
  return iStack_6;
}

