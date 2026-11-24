
void FUN_26e0_000b(undefined2 param_1)

{
  byte bVar1;
  undefined1 *unaff_DI;
  undefined2 unaff_ES;
  
  bVar1 = (byte)((uint)param_1 >> 8);
  *unaff_DI = *(undefined1 *)ZEXT24((char *)s_0123456789ABCDEF_27c4_5cf9 + (bVar1 >> 4));
  unaff_DI[1] = *(undefined1 *)ZEXT24((char *)s_0123456789ABCDEF_27c4_5cf9 + (bVar1 & 0xf));
  unaff_DI[2] = *(undefined1 *)
                 ZEXT24((char *)s_0123456789ABCDEF_27c4_5cf9 + (byte)((byte)param_1 >> 4));
  unaff_DI[3] = *(undefined1 *)ZEXT24((char *)s_0123456789ABCDEF_27c4_5cf9 + ((byte)param_1 & 0xf));
  return;
}

