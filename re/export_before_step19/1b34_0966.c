
void __cdecl16far FUN_1b34_0966(void)

{
  int iVar1;
  int iVar2;
  
  iVar1 = DAT_27c4_3d56;
  if (((DAT_27c4_60bc & 1) != 0) && (0 < DAT_27c4_3d56)) {
    DAT_27c4_3d56 = DAT_27c4_3d56 + -1;
    FUN_112a_0006();
    DAT_27c4_5a14 =
         (*(int *)(DAT_27c4_3d56 * 10 + 0x436c) - *(int *)(DAT_27c4_3d56 * 10 + 0x4368)) / 2 +
         *(int *)(DAT_27c4_3d56 * 10 + 0x4368);
    DAT_27c4_5a16 =
         (*(int *)(DAT_27c4_3d56 * 10 + 0x436e) - *(int *)(DAT_27c4_3d56 * 10 + 0x436a)) / 2 +
         *(int *)(DAT_27c4_3d56 * 10 + 0x436a);
  }
  if (((DAT_27c4_60bc & 2) != 0) && (DAT_27c4_3d56 < DAT_27c4_5e66 + -1)) {
    DAT_27c4_3d56 = DAT_27c4_3d56 + 1;
    FUN_112a_0006();
    DAT_27c4_5a14 =
         (*(int *)(DAT_27c4_3d56 * 10 + 0x436c) - *(int *)(DAT_27c4_3d56 * 10 + 0x4368)) / 2 +
         *(int *)(DAT_27c4_3d56 * 10 + 0x4368);
    DAT_27c4_5a16 =
         (*(int *)(DAT_27c4_3d56 * 10 + 0x436e) - *(int *)(DAT_27c4_3d56 * 10 + 0x436a)) / 2 +
         *(int *)(DAT_27c4_3d56 * 10 + 0x436a);
  }
  if ((DAT_27c4_60bc & 4) != 0) {
    DAT_27c4_463c = 0xffff;
    FUN_112a_0006();
  }
  if (((DAT_27c4_5da8 == '\x01') && (DAT_27c4_3d56 == iVar1)) &&
     (iVar2 = FUN_1f95_000f(DAT_27c4_5a14,DAT_27c4_5a16,0x4368,0x27c4,DAT_27c4_5e66,0xffff),
     iVar2 != -1)) {
    DAT_27c4_3d56 = iVar2;
  }
  if (iVar1 != DAT_27c4_3d56) {
    DAT_27c4_3d4c = 0x4f;
    DAT_27c4_4282 = 0x14;
  }
  FUN_1b34_078e();
  FUN_168f_1fc8();
  return;
}

