import subprocess
import json

def run_ollama(model: str, prompt: str):
    """
    Jalankan perintah ke Ollama lewat command line.
    Pastikan Ollama sudah terinstal dan model sudah di-pull.
    """
    try:
        # Jalankan perintah ollama run dan kirim prompt
        result = subprocess.run(
            ["ollama", "run", model],
            input=prompt.encode('utf-8'),
            capture_output=True
        )
        output = result.stdout.decode('utf-8')
        return output.strip()
    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    model_name = "gemma3:1b"  # bisa diganti: mistral, codellama, dll
    prompt_text = "Jelaskan teori relativitas secara singkat."
    
    response = run_ollama(model_name, prompt_text)
    print("Hasil dari Ollama:\n", response)
