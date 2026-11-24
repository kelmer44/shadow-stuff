
void __cdecl16far FUN_223e_02d3(char *param_1)

{
  char *pcVar1;
  char *pcVar2;
  char *pcVar3;
  undefined2 uVar4;
  
  uVar4 = (undefined2)((ulong)param_1 >> 0x10);
  pcVar3 = (char *)param_1;
  while( true ) {
    pcVar1 = pcVar3;
    pcVar2 = pcVar3 + 1;
    if (*pcVar1 == '\0') break;
    pcVar3 = pcVar3 + 3;
    *(undefined2 *)((byte)(*pcVar1 << 1) + 0xe) = *(undefined2 *)pcVar2;
  }
  return;
}

