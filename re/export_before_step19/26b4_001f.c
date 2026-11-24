
uint __cdecl16far FUN_26b4_001f(byte param_1,int *param_2)

{
  uint *puVar1;
  byte bVar2;
  int iVar3;
  int *piVar4;
  undefined2 uVar5;
  
  bVar2 = param_1;
  while( true ) {
    iVar3 = *param_2;
    *param_2 = *param_2 + 1;
    piVar4 = (int *)param_2;
    uVar5 = (undefined2)((ulong)param_2 >> 0x10);
    if (SCARRY2(iVar3,1) != *param_2 < 0) break;
    *param_2 = *param_2 + -1;
    if (((piVar4[1] & 0x90U) != 0) || ((piVar4[1] & 2U) == 0)) {
      piVar4[1] = piVar4[1] | 0x10;
      return 0xffff;
    }
    while( true ) {
      uVar5 = (undefined2)((ulong)param_2 >> 0x10);
      piVar4 = (int *)param_2;
      piVar4[1] = piVar4[1] | 0x100;
      if (piVar4[3] != 0) break;
      if ((DAT_27c4_5cbc != 0) || (piVar4 != (int *)0x5b12)) {
        if (((bVar2 == 10) &&
            (((piVar4[1] & 0x40U) == 0 &&
             (iVar3 = FUN_2670_0007((int)(char)piVar4[2],0x5cf0,0x27c4,1), iVar3 != 1)))) ||
           (iVar3 = FUN_2670_0007((int)(char)((int *)param_2)[2],&param_1), iVar3 != 1)) {
          uVar5 = (undefined2)((ulong)param_2 >> 0x10);
          if ((((int *)param_2)[1] & 0x200U) == 0) {
            puVar1 = (uint *)((int *)param_2 + 1);
            *puVar1 = *puVar1 | 0x10;
            return 0xffff;
          }
        }
        return (uint)bVar2;
      }
      iVar3 = FUN_262d_0001((int)*(char *)0x5b16);
      if (iVar3 == 0) {
        ((int *)param_2)[1] = ((int *)param_2)[1] & 0xfdff;
      }
      if ((((int *)param_2)[1] & 0x200U) == 0) {
        uVar5 = 0;
      }
      else {
        uVar5 = 2;
      }
      FUN_262e_0009((int *)param_2,param_2._2_2_,0,0,uVar5,0x200);
    }
    if (*param_2 == 0) {
      *param_2 = -1 - piVar4[3];
    }
    else {
      iVar3 = FUN_26a3_0004(piVar4,uVar5);
      if (iVar3 != 0) {
        return 0xffff;
      }
    }
  }
  piVar4[6] = piVar4[6] + 1;
  *(byte *)((int)*(undefined4 *)(piVar4 + 6) + -1) = bVar2;
  if (((piVar4[1] & 8U) != 0) &&
     (((bVar2 == 10 || (bVar2 == 0xd)) && (iVar3 = FUN_26a3_0004(piVar4,uVar5), iVar3 != 0)))) {
    return 0xffff;
  }
  return (uint)bVar2;
}

