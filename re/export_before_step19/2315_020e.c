
void __cdecl16near FUN_2315_020e(void)

{
  int in_CX;
  undefined2 *unaff_SI;
  
  do {
    *unaff_SI = CONCAT11((char)*unaff_SI,(char)((uint)*unaff_SI >> 8));
    unaff_SI = unaff_SI + 1;
    in_CX = in_CX + -1;
  } while (in_CX != 0);
  return;
}

