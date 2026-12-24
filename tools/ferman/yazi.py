# Ferman ve geçiş ekranı yazı tipleri: Cinzel 800 (rakamlar ve büyük harfler), Alegreya 700 (Türkçe + temel Latin), ikisi de SIL Open Font License 1.1
# Kaynak: npm @fontsource/cinzel ve @fontsource/alegreya (5.3.1), f/cinzel ve f/alegreya altına açılır. fonttools ve brotli gerekir.
# Dikkat: ı (U+0131) latin-ext değil latin parçasındadır.
# Çıktılar data/ferman.js içindeki "cz" (cz1), "cx" (cz2), "a1", "a2" alanlarına base64 olarak konur.
import sys,base64,os;sys.path.insert(0,'pk')
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.merge import Merger
def al(src,metin,out):
    o=subset.Options();o.flavor='woff2';o.layout_features=['kern','lnum','liga','locl'];o.hinting=False;o.desubroutinize=True
    f=subset.load_font(src,o);s=subset.Subsetter(o);s.populate(text=metin);s.subset(f);subset.save_font(f,out,o);return os.path.getsize(out)
P='f/%s/package/files/%s-%s-%d-normal.woff2'
import string
print(al(P%('cinzel','cinzel','latin',800),'0123456789.,−-–— '+string.ascii_uppercase+'ÇÖÜÂÎÛ','cz1.woff2'))
print(al(P%('cinzel','cinzel','latin-ext',800),'ĞİŞ','cz2.woff2'))
print(al(P%('alegreya','alegreya','latin',700),string.ascii_letters+string.digits+' .,;:!?\'"()+-–—’‘“”·…&/%_@#*=çÇöÖüÜâÂîÎûÛéÉı','al1.woff2'))
print(al(P%('alegreya','alegreya','latin-ext',700),'ğĞİşŞ','al2.woff2'))
