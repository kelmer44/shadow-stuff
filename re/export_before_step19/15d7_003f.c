
undefined2 __cdecl16far FUN_15d7_003f(undefined2 param_1,undefined2 param_2)

{
  char cVar1;
  int iVar2;
  char *pcVar3;
  undefined2 uVar4;
  undefined1 *puVar5;
  uint in_DX;
  uint uVar6;
  uint uVar7;
  undefined2 unaff_SS;
  long lVar8;
  undefined4 uStack_12;
  undefined2 local_a;
  undefined2 uStack_8;
  uint uStack_6;
  uint uStack_4;
  
  uStack_6 = FUN_2784_0000((char *)s_COMSPEC_27c4_5d6e,0x27c4);
  uVar6 = in_DX | uStack_6;
  if (uVar6 == 0) {
    DAT_27c4_007f = 2;
  }
  else {
    uStack_4 = in_DX;
    iVar2 = FUN_268b_000e(param_1,param_2);
    iVar2 = iVar2 + 5;
    if (iVar2 < 0x81) {
      pcVar3 = (char *)FUN_25ae_0008(iVar2);
      uStack_12 = (char *)CONCAT22(uVar6,pcVar3);
      uVar7 = uVar6 | (uint)pcVar3;
      if (uVar7 != 0) {
        if (iVar2 == 5) {
          *uStack_12 = '\0';
          pcVar3[1] = '\r';
        }
        else {
          *uStack_12 = (char)iVar2 + -2;
          uStack_12 = (char *)CONCAT22(uVar6,pcVar3 + 1);
          cVar1 = FUN_2784_0073();
          *uStack_12 = cVar1;
          uVar4 = FUN_27ba_0006(pcVar3 + 2,uVar6,0x5d76,0x27c4);
          puVar5 = (undefined1 *)FUN_27ba_0006(uVar4,uVar7,param_1,param_2);
          uStack_12 = (char *)CONCAT22(uVar7,puVar5);
          *uStack_12 = 0xd;
          uStack_12 = (char *)CONCAT22(uVar7,puVar5 + (1 - iVar2));
        }
        lVar8 = FUN_276c_0006(&local_a,unaff_SS,uStack_6,uStack_4,DAT_27c4_0071,DAT_27c4_0073);
        if (lVar8 == 0) {
          DAT_27c4_007f = 8;
          FUN_2735_000d((char *)uStack_12,uStack_12._2_2_);
          return 0xffff;
        }
        (*DAT_27c4_5ae0)(0x276c);
        FUN_1000_0570(uStack_6,uStack_4,(char *)uStack_12,uStack_12._2_2_,lVar8);
        FUN_2735_000d(local_a,uStack_8);
        FUN_2735_000d((char *)uStack_12,uStack_12._2_2_);
        return 0;
      }
    }
    DAT_27c4_007f = 8;
  }
  return 0xffff;
}

