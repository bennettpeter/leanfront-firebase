#!/usr/bin/env python3

import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent
MESSAGE_DIR = PROJECT_ROOT / "RemoteConfig" / "message"
TEMPLATE_PATH = PROJECT_ROOT / "remoteconfig.template.json"


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def main() -> None:
    template = load_json(TEMPLATE_PATH)
    parameters = template.setdefault("parameters", {})
    # print (parameters)
    print(parameters.keys())

    for message_path in sorted(MESSAGE_DIR.glob("*.json")):
        # message = Path(message_path).read_text(encoding="utf-8")
        message = load_json(message_path)
        parameter_name = message_path.stem
        print(f"Processing {parameter_name} from {message_path}")
        if parameter_name == "default":
            parameters["message"]["defaultValue"]["value"] = json.dumps(message, ensure_ascii=False, separators=(",", ":"))
        else:
            parameters["message"]["conditionalValues"][parameter_name]["value"] = json.dumps(message, ensure_ascii=False, separators=(",", ":"))
        # parameter = parameters[parameter_name]
        # default_value = parameter.setdefault("defaultValue", {})
        # default_value["value"] = json.dumps(message, ensure_ascii=False)

    with TEMPLATE_PATH.open("w", encoding="utf-8") as handle:
        json.dump(template, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


if __name__ == "__main__":
    main()
