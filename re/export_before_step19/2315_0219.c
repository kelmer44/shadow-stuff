
void __cdecl16near FUN_2315_0219(void)

{
  undefined2 uVar1;
  int in_CX;
  undefined2 *unaff_SI;
  
  do {
    uVar1 = unaff_SI[1];
    unaff_SI[1] = CONCAT11((char)*unaff_SI,(char)((uint)*unaff_SI >> 8));
    *unaff_SI = CONCAT11((char)uVar1,(char)((uint)uVar1 >> 8));
    unaff_SI = unaff_SI + 2;
    in_CX = in_CX + -1;
  } while (in_CX != 0);
  return;
}

