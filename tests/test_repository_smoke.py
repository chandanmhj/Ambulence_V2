from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RepositorySmoke(unittest.TestCase):
    def test_document_heads(self):
        from html.parser import HTMLParser

        class Head(HTMLParser):
            def handle_starttag(self, tag, attrs):
                if tag == "meta":
                    attributes = dict(attrs)
                    keys.append(attributes.get("name") or attributes.get("property"))
                elif tag == "title":
                    keys.append(tag)

        for path in ['frontend/index.html']:
            with self.subTest(path=path):
                keys = []
                source = (ROOT / path).read_text(encoding="utf8")
                Head().feed(source.split("</head>")[0])
                required = ['title', 'robots'] if path == 'raw_design.html' else ['title', 'description', 'og:title', 'og:description']
                for key in required:
                    self.assertEqual(keys.count(key), 1, key)

    def test_python_sources_compile(self):
        for relative in (
            'backend/auth.py',
            'backend/auth_deps.py',
            'backend/auth_routes.py',
            'backend/classify_hospitals_v2.py',
            'backend/db.py',
            'backend/email_utils.py',
            'backend/emergency_classifier.py',
            'backend/hospital_selector.py',
            'backend/main.py',
            'backend/ml_models/generate_synthetic_data.py',
            'backend/ml_models/predictor.py',
            'backend/ml_models/train_clear_time_model.py',
            'backend/ml_models/train_eat_model.py',
            'backend/models.py',
            'backend/rate_limit.py',
            'backend/routing.py',
            'backend/simulation.py',
        ):
            with self.subTest(path=relative):
                compile((ROOT / relative).read_bytes(), relative, "exec")

    def test_frontend_package_json_scripts(self):
        import json

        manifest = json.loads((ROOT / "frontend/package.json").read_text())
        self.assertTrue(manifest["scripts"]["build"].strip())
        self.assertTrue(manifest.get("dependencies") or manifest.get("devDependencies"))


if __name__ == "__main__":
    unittest.main()
