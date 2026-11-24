
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far
FUN_256f_0091(uint param_1,undefined2 param_2,uint param_3,undefined2 param_4,byte *param_5)

{
  byte *pbVar1;
  byte bVar2;
  uint uVar3;
  byte *pbVar4;
  undefined2 uVar5;
  bool bVar6;
  
  bVar6 = CARRY2(param_3,param_1);
  FUN_256f_000f();
  if (!bVar6) {
    uVar5 = (undefined2)((ulong)param_5 >> 0x10);
    _DAT_1fc3_03d0 = &stack0x0010;
    pbVar4 = (byte *)param_5;
    while( true ) {
      pbVar1 = pbVar4 + 1;
      if (*pbVar4 == 0) break;
      if (*pbVar4 == 0x25) {
        pbVar4 = pbVar4 + 2;
        bVar2 = *pbVar1;
        if (bVar2 == 0) {
          return;
        }
        if ((0x60 < bVar2) && (bVar2 < 0x7b)) {
          bVar2 = bVar2 - 0x20;
        }
        if (bVar2 < 0x42) {
          return;
        }
        if (0x57 < bVar2) {
          return;
        }
        uVar3 = (uint)(byte)(bVar2 + 0xbe) * 2;
        bVar6 = 0xa5bb < uVar3;
        (*(code *)*(undefined2 *)(uVar3 + 0x5a44))();
        if (bVar6) {
          return;
        }
      }
      else {
        FUN_256f_00f4();
        pbVar4 = pbVar1;
      }
    }
  }
  return;
}

