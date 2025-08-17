# scripts/print_config.py
import argparse, json
from config_loader_util import load_config, validate_cfg
try:
    import yaml
except ModuleNotFoundError:
    yaml = None

p = argparse.ArgumentParser()
p.add_argument("--env", default=None)
p.add_argument("--config-dir", default="config")
p.add_argument("--format", choices=["yaml","json"], default="yaml")
args = p.parse_args()

cfg = load_config(env=args.env, config_dir=args.config_dir)
validate_cfg(cfg)

if args.format == "yaml" and yaml:
    print(yaml.safe_dump(cfg, sort_keys=True, allow_unicode=True))
else:
    print(json.dumps(cfg, indent=2, sort_keys=True, ensure_ascii=False))
