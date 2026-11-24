
void __cdecl16far FUN_168f_09d2(char *param_1,uint param_2,uint param_3)

{
  char cVar1;
  bool bVar2;
  char *pcStack_c;
  uint uStack_8;
  uint uStack_6;
  
  pcStack_c = param_1;
  uStack_6 = 0;
  uStack_8 = 0;
  while( true ) {
    if ((param_3 <= uStack_6) && ((uStack_6 != param_3 || (param_2 <= uStack_8)))) break;
    cVar1 = FUN_1000_0411();
    *pcStack_c = *pcStack_c - cVar1;
    pcStack_c = (char *)CONCAT22(pcStack_c._2_2_,(char *)pcStack_c + 1);
    bVar2 = 0xfffe < uStack_8;
    uStack_8 = uStack_8 + 1;
    uStack_6 = uStack_6 + bVar2;
  }
  return;
}

