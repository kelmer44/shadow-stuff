
void __cdecl16far FUN_168f_1d68(undefined2 param_1,undefined4 param_2)

{
  char cVar1;
  int iVar2;
  undefined2 uVar3;
  
  uVar3 = (undefined2)((ulong)param_2 >> 0x10);
  iVar2 = (int)param_2;
  cVar1 = *(char *)(iVar2 + 0x17);
  if ((cVar1 == '\x01') || (cVar1 == '\x02')) {
    FUN_168f_1bf0(param_1,iVar2,uVar3);
  }
  else if (((cVar1 == '\x06') && (*(char *)(iVar2 + 0x19) == '\x06')) &&
          (*(char *)(iVar2 + 0x18) == '\0')) {
    *(undefined1 *)(iVar2 + 0x19) = 0;
    FUN_168f_11f2(iVar2,uVar3);
    if (*(char *)(iVar2 + 10) == '\x01') {
      FUN_1d54_0645((undefined2 *)&DAT_27c4_2e54,0x27c4,*(undefined2 *)(iVar2 + 0x1a));
    }
  }
  else {
    FUN_168f_1cbf(param_1,iVar2,uVar3);
  }
  return;
}

