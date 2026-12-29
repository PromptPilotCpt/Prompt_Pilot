[README.md](https://github.com/user-attachments/files/36987997/README.md)
# Prompt Pilot

Prompt Pilot is a ComfyUI custom node that builds enhanced prompts from an idea and configurable style, composition, subject, environment, and lighting choices. It returns an enhanced prompt and a summary of the selections used.

## Installation

From your ComfyUI installation:

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/PromptPilotCpt/Prompt_Pilot.git
```

Restart ComfyUI after installation. No additional Python packages are required. The node uses ComfyUI's installed text encoders; select one in the node.

## Usage

Add **Prompt Pilot** from the `MOSS/prompt` category. Enter an idea, choose the text encoder and options (or use `random` for supported choices), then connect the `enhanced_prompt` and/or `selections_used` string outputs to the rest of your workflow.

The included browser extension adds visual section headings to the node interface.

## License

MIT. See [LICENSE](LICENSE).
