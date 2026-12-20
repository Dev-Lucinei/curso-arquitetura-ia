import json
import sys
import threading
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "labs"))
sys.path.insert(0, str(ROOT / "app"))
sys.path.insert(0, str(ROOT / "scripts"))

import build_data  # noqa: E402
import corretores  # noqa: E402
import server  # noqa: E402


class TestDados(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "app/data/chapters.json").read_text(encoding="utf-8"))

    def test_15_capitulos_8_estacoes(self):
        self.assertEqual(len(self.data["chapters"]), 15)
        for c in self.data["chapters"]:
            self.assertEqual(len(c["stations"]), 8, c["title"])
            self.assertTrue(c["objective"] and c["piece"] and c["acceptance"])

    def test_videos_com_conteudo_abaixo(self):
        total = 0
        for c in self.data["chapters"]:
            self.assertGreaterEqual(len(c["videos"]), 1, c["title"])
            for v in c["videos"]:
                total += 1
                self.assertTrue(v["url"].startswith("https://www.youtube.com/watch?v="))
                self.assertTrue(v["summary"] and v["concepts"] and v["insights"] and v["checklist"])
                self.assertEqual(v["quiz"]["answer"], 0)
        self.assertEqual(total, 66)

    def test_diagrama_quiz_cenario_lab(self):
        for c in self.data["chapters"]:
            self.assertGreaterEqual(len(c["diagram"]), 5)
            self.assertEqual(len(c["exit_quiz"]), 2)
            self.assertEqual(len(c["scenario"]["options"]), 3)
            self.assertEqual(len(c["lab"]["fields"]), 4)
            self.assertIn("min_chars", c["lab"]["rules"])

    def test_gerador_parse_15_modulos(self):
        mods = build_data.parse_modules((ROOT / "CURSO.md").read_text(encoding="utf-8"))
        self.assertEqual([m["module"] for m in mods], list(range(15)))


ENTREGA_BOA = """# Entrega
## Desenho
Loop com estado tipado, limite de iterações e verifier de testes a cada passo.
## Evidência
5/5 cenários verdes, incluindo impossível declarando blocked; exit 0.
## Limites
Não edita fora do workspace; para no limite e declara bloqueio sem inventar.
## Riscos
- Risco 1: loop infinito. Mitigação: limite de iterações com corte tipado.
- Risco 2: custo alto. Mitigação: orçamento por tarefa medido no trace.
"""


class TestCorretores(unittest.TestCase):
    def test_entrega_boa_aprova(self):
        self.assertEqual(corretores.corrigir_entrega(ENTREGA_BOA), [])

    def test_entrega_vaga_reprova(self):
        erros = corretores.corrigir_entrega("## Desenho\nparece funcionar\n")
        self.assertGreaterEqual(len(erros), 3)

    def test_capitulo1_reaproveitado(self):
        erros = corretores.corretor_cap1.corrigir(
            str(ROOT / "capitulo-01/gabarito/FICHA.exemplo.md"))
        self.assertEqual(erros, [])


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.port = cls.httpd.server_address[1]
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}", timeout=5) as r:
            return r.status, r.read().decode()

    def test_rotas(self):
        status, html = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn("Curso Interativo", html)
        status, health = self.get("/api/health")
        self.assertTrue(json.loads(health)["ok"])
        status, chapters = self.get("/api/chapters")
        self.assertEqual(len(json.loads(chapters)["chapters"]), 15)
        status, dados = self.get("/data/chapters.json")
        self.assertEqual(len(json.loads(dados)["chapters"]), 15)


if __name__ == "__main__":
    unittest.main()
