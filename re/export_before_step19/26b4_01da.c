
uint __stdcall16far FUN_26b4_01da(int *param_1,int param_2,byte *param_3)

{
  byte bVar1;
  byte *pbVar2;
  int iVar3;
  uint uVar4;
  int *piVar5;
  uint uVar6;
  undefined2 uVar7;
  
  uVar6 = param_2 + 1;
  uVar7 = (undefined2)((ulong)param_1 >> 0x10);
  piVar5 = (int *)param_1;
  if ((piVar5[1] & 8U) == 0) {
    if ((((piVar5[1] & 0x40U) == 0) || (piVar5[3] == 0)) || (uVar6 <= (uint)piVar5[3])) {
      do {
        uVar6 = uVar6 - 1;
        if (uVar6 == 0) {
          return 0;
        }
        iVar3 = *param_1;
        *param_1 = *param_1 + 1;
        if (SCARRY2(iVar3,1) == *param_1 < 0) {
          uVar4 = FUN_26b4_0000(CONCAT11((char)(uVar6 >> 8),*param_3),piVar5,uVar7);
        }
        else {
          bVar1 = *param_3;
          piVar5[6] = piVar5[6] + 1;
          *(byte *)((int)*(undefined4 *)(piVar5 + 6) + -1) = bVar1;
          uVar4 = (uint)bVar1;
        }
        param_3 = (byte *)CONCAT22(param_3._2_2_,(byte *)param_3 + 1);
      } while (uVar4 != 0xffff);
    }
    else if ((*param_1 == 0) || (iVar3 = FUN_26a3_0004(piVar5,uVar7), iVar3 == 0)) {
      iVar3 = FUN_2670_0007((int)(char)piVar5[2],(byte *)param_3,param_3._2_2_,param_2);
      uVar6 = param_2 - iVar3;
    }
    else {
      uVar6 = 0;
    }
  }
  else {
    do {
      pbVar2 = param_3;
      uVar6 = uVar6 - 1;
      if (uVar6 == 0) {
        return 0;
      }
      param_3 = (byte *)CONCAT22(param_3._2_2_,(byte *)param_3 + 1);
      iVar3 = FUN_26b4_001f((int)(char)*pbVar2,piVar5,uVar7);
    } while (iVar3 != -1);
  }
  return uVar6;
}

