
void __cdecl16near FUN_26e0_0060(void)

{
  int unaff_BP;
  int unaff_DI;
  int iVar1;
  undefined2 unaff_SS;
  
  iVar1 = unaff_DI - (unaff_BP + -0x52);
  (*(code *)*(undefined2 *)(unaff_BP + 0x12))
            (0x26e0,*(undefined2 *)(unaff_BP + 0xe),*(undefined2 *)(unaff_BP + 0x10),iVar1,
             unaff_BP + -0x52);
  *(undefined1 *)(unaff_BP + -0x53) = 0x50;
  *(int *)(unaff_BP + -0x56) = *(int *)(unaff_BP + -0x56) + iVar1;
  return;
}

