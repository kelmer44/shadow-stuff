
int __cdecl16far FUN_2610_000a(undefined2 param_1,undefined2 param_2,uint param_3)

{
  code *pcVar1;
  int iVar2;
  undefined2 unaff_BP;
  bool bVar3;
  
  bVar3 = false;
  pcVar1 = (code *)swi(0x21);
  iVar2 = (*pcVar1)();
  if (bVar3) {
    iVar2 = FUN_25a4_000a(iVar2);
  }
  else {
    *(uint *)(iVar2 * 2 + 0x5c8e) = param_3 & 0xf8ff | 0x8000;
  }
  return iVar2;
}

