
void __cdecl16far FUN_18dd_1722(int param_1,int param_2,int param_3,int param_4)

{
  int iVar1;
  undefined2 unaff_SS;
  undefined4 uStack_22;
  undefined4 uStack_1e;
  int local_1a;
  int iStack_18;
  int iStack_16;
  undefined2 uStack_14;
  int ***pppiStack_12;
  int local_e;
  int iStack_c;
  int iStack_a;
  int iStack_8;
  int ***pppiStack_6;
  
  iVar1 = param_1 * 0x34;
  uStack_22 = (int *)CONCAT22(0x27c4,(undefined2 *)&DAT_27c4_2e54 + param_1 * 0x1a);
  uStack_1e = (int *)CONCAT22(0x27c4,(undefined2 *)&DAT_27c4_2e54 + param_2 * 0x1a);
  _pppiStack_12 = (int ****)CONCAT22(unaff_SS,&local_1a);
  _pppiStack_6 = (int ****)CONCAT22(unaff_SS,&local_e);
  *_pppiStack_12 = (int ***)(*uStack_22 - (uint)(byte)((undefined1 *)&DAT_27c4_2e69)[iVar1]);
  _pppiStack_12 = (int ****)CONCAT22(unaff_SS,&iStack_18);
  *_pppiStack_12 =
       (int ***)(((undefined2 *)&DAT_27c4_2e56)[param_1 * 0x1a] -
                (uint)(byte)((undefined1 *)&DAT_27c4_2e6a)[iVar1]);
  _pppiStack_12 = (int ****)CONCAT22(unaff_SS,&iStack_16);
  *_pppiStack_12 = (int ***)((uint)(byte)((undefined1 *)&DAT_27c4_2e69)[iVar1] + *uStack_22);
  _pppiStack_12 = (int ****)CONCAT22(unaff_SS,&uStack_14);
  *_pppiStack_12 = (int ***)((undefined2 *)&DAT_27c4_2e56)[param_1 * 0x1a];
  _pppiStack_12 = (int ****)CONCAT22(unaff_SS,&pppiStack_12);
  *_pppiStack_6 = (int ***)(*uStack_1e - (param_3 >> 1));
  _pppiStack_6 = (int ****)CONCAT22(unaff_SS,&iStack_c);
  *_pppiStack_6 = (int ***)(((undefined2 *)&DAT_27c4_2e56)[param_2 * 0x1a] - (param_4 >> 1));
  _pppiStack_6 = (int ****)CONCAT22(unaff_SS,&iStack_a);
  *_pppiStack_6 = (int ***)((param_3 >> 1) + *uStack_1e);
  _pppiStack_6 = (int ****)CONCAT22(unaff_SS,&iStack_8);
  *_pppiStack_6 = (int ***)(((undefined2 *)&DAT_27c4_2e56)[param_2 * 0x1a] + (param_4 >> 1));
  _pppiStack_6 = (int ****)CONCAT22(unaff_SS,&pppiStack_6);
  FUN_234a_000e(&local_1a);
  return;
}

