#include "comet/graphics.h"
int main(){ Comet::CometSurface s; s.create(320,200,Graphics::PixelFormat::createFormatCLUT8()); s.putPixel(1,1,3); s.drawLine(0,0,10,10,5); s.free(); return 0; }
