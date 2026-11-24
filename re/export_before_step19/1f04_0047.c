
void __cdecl16far FUN_1f04_0047(undefined1 *param_1,uint param_2,char param_3)

{
  undefined1 uVar1;
  undefined1 *puVar2;
  undefined2 uVar3;
  bool bVar4;
  
  bVar4 = 0xfffd < param_2;
  param_2._0_1_ = (char)param_2 + '\x02';
  uVar3 = (undefined2)((ulong)param_1 >> 0x10);
  puVar2 = (undefined1 *)param_1;
  *param_1 = 0;
  puVar2[0x1b] = (char)param_2;
  uVar1 = FUN_1000_0531();
  puVar2[0x1c] = uVar1;
  puVar2[0x1d] = param_3 + bVar4;
  FUN_2693_0004(DAT_27c4_5e92,DAT_27c4_5e94,puVar2,uVar3,0x20);
  return;
}

