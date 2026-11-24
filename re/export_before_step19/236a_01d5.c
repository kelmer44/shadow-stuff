
void __cdecl16near FUN_236a_01d5(void)

{
  int in_AX;
  int iVar1;
  int in_DX;
  int *piVar2;
  int *piVar3;
  
  iVar1 = 6;
  piVar2 = (int *)((char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 0xe);
  do {
    piVar3 = piVar2;
    piVar2 = piVar3 + 2;
    if ((in_DX == *piVar2) && (in_AX == piVar3[3])) break;
    iVar1 = iVar1 + -1;
  } while (iVar1 != 0);
  *piVar2 = 0;
  piVar3[3] = 0;
  return;
}

