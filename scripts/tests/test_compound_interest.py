"""Regresión de la simulación de capitalización y retiradas (euros reales)."""
from decimal import Decimal as D, localcontext
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[2]

class CompoundInterestTests(unittest.TestCase):
    def test_exact_model_and_published_values(self):
        article=(ROOT/"app"/"interes-compuesto.md").read_text(encoding="utf-8")
        with localcontext() as ctx:
            ctx.prec=50
            r=D("0.076")
            principal=D(3000)
            c=principal*(1+r)**67
            i=(1+r)**(D(1)/12)-1
            p=c*i/(1-(1+i)**(-300))
            self.assertEqual(c.quantize(D(".01")),D("406016.27"))
            self.assertEqual(p.quantize(D(".01")),D("2960.25"))
            self.assertEqual((p*300).quantize(D(".01")),D("888075.69"))
            balance=c
            for _ in range(300):
                balance=balance*(1+i)-p
            self.assertLess(abs(balance),D("1e-30"))
            def european(value):
                return f"{value:,.2f}".replace(",","_").replace(".",",").replace("_",".")
            for age in (0,10,20,30,40,50,60,67):
                # es-ES locale does not insert a thousands separator for four-digit numbers.
                value=principal*(1+r)**age
                formatted=european(value) if value>=10000 else f"{value:.2f}".replace(".",",")
                self.assertIn(formatted+" €",article)
            for value in (c,p*300,p*300-c,c*D("1.02")**67,p*D("1.02")**67):
                formatted=european(value) if value>=10000 else f"{value:.2f}".replace(".",",")
                self.assertIn(formatted+" €",article)
        self.assertIn("Rentabilidad futura no está garantizada".lower(),article.lower())
        self.assertIn("https://x.com/LARREALIDAD/status/2132471327072109029",article)
        self.assertIn("https://snowball-analytics.com/tools/calculator/sp500/annual-returns",article)
        self.assertIn("https://historyofmarket.com/sp500/returns-by-period/",article)
        self.assertIn("riesgo de secuencia",article)
        self.assertIn("href: \"./interes-compuesto.html\"", (ROOT/"app"/"index.md").read_text(encoding="utf-8"))
