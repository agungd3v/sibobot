import os
import subprocess

def generate_build_modelfile(
    model_name: str,
    base_model: str,
    system_prompt: str,
    temperature: float = 0.5,
    additional_params: dict = None,
    output_dir: str = "src/models"
):
    model_path = os.path.join(output_dir, model_name)
    os.makedirs(model_path, exist_ok=True)

    modelfile_path = os.path.join(model_path, "Modelfile")

    lines = []
    lines.append(f"FROM {base_model}")
    lines.append(f'SYSTEM """\n{system_prompt.strip()}\n"""')
    lines.append(f"PARAMETER temperature {temperature}")
    
    if additional_params:
        for k, v in additional_params.items():
            lines.append(f"PARAMETER {k} {v}")

    with open(modelfile_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    
    print(f"✅ Modelfile berhasil dibuat di: {modelfile_path}")
    print(f"🚧 Membuat model {model_name}...")

    try:
        subprocess.run(
            ["ollama", "create", model_name, "-f", "Modelfile"],
            cwd=model_path,
            check=True
        )
        print(f"Berhasil membuat model `{model_name}`!")
    except subprocess.CalledProcessError as e:
        print(f"Gagal membuat model `{model_name}`:\n{e}")

