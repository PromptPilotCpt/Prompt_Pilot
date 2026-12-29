
import { app } from "../../scripts/app.js";

const NODE_NAME = "PromptPilot";
const NODE_WIDTH = 1180;

// Section headers are attached to the first widget in each section.
const SECTIONS = [
    { before: "text_encoder", title: "TEXT ENCODER" },
    { before: "idea", title: "PROMPT ADD ON" },

    { before: "genre_style", title: "CAMERA, COMPOSITION & IMAGE STYLE" },

    { before: "female_subject_framing", title: "FEMALE" },
    { before: "female_everyday_attire", title: "FEMALE OUTFITS - SELECT ONE" },
    { before: "female_outfit_coverage", title: "FEMALE OUTFIT COVERAGE" },

    { before: "male_subject_framing", title: "MALE" },
    { before: "male_everyday_attire", title: "MALE OUTFITS - SELECT ONE" },
    { before: "male_outfit_coverage", title: "MALE OUTFIT COVERAGE" },

    { before: "male_female_interaction_pose", title: "MALE & FEMALE INTERACTION POSES" },
    { before: "activities", title: "ACTIVITIES" },
    { before: "location", title: "LOCATION & ENVIRONMENT" },
    { before: "lighting_source", title: "LIGHTING" },
    { before: "time_of_day", title: "TIME & WEATHER" },
    { before: "creative_randomness", title: "GENERATION SETTINGS" },
];

// Exactly three columns, in the requested order.
const COLUMNS = [
    [
        "CAMERA, COMPOSITION & IMAGE STYLE",
        "MALE & FEMALE INTERACTION POSES",
        "ACTIVITIES",
        "LOCATION & ENVIRONMENT",
        "LIGHTING",
        "TIME & WEATHER",
        "GENERATION SETTINGS",
    ],
    [
        "FEMALE",
        "FEMALE OUTFITS - SELECT ONE",
        "FEMALE OUTFIT COVERAGE",
    ],
    [
        "MALE",
        "MALE OUTFITS - SELECT ONE",
        "MALE OUTFIT COVERAGE",
    ],
];

const CSS = `
.pp-root {
    box-sizing: border-box;
    width: 100%;
    padding: 8px;
    background: var(--comfy-menu-bg, #20242b);
    color: var(--input-text, #ddd);
    font: 12px Arial, sans-serif;
}

.pp-top {
    display: flex;
    flex-direction: column;
    gap: 8px;
    margin-bottom: 9px;
}

.pp-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 8px;
    align-items: start;
    width: 100%;
}

.pp-column {
    min-width: 0;
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.pp-section {
    min-width: 0;
    border: 1px solid #414956;
    border-radius: 5px;
    overflow: hidden;
    background: rgba(0, 0, 0, .12);
}

.pp-heading {
    box-sizing: border-box;
    background: #343b46;
    color: #fff;
    font-weight: 700;
    font-size: 10px;
    line-height: 1.3;
    padding: 7px 6px;
    overflow-wrap: anywhere;
}

.pp-fields {
    padding: 5px;
    display: flex;
    flex-direction: column;
    gap: 5px;
}

.pp-field {
    min-width: 0;
    display: flex;
    flex-direction: column;
    gap: 3px;
}

.pp-label {
    font-size: 10px;
    color: #aeb7c3;
    overflow-wrap: anywhere;
}

.pp-control {
    box-sizing: border-box;
    width: 100%;
    min-width: 0;
    height: 27px;
    border: 1px solid #454d59;
    border-radius: 4px;
    background: #292e36;
    color: #e6e9ed;
    padding: 4px 6px;
    font: 11px Arial, sans-serif;
}

.pp-control:focus {
    outline: 1px solid #7c9bc5;
    border-color: #7c9bc5;
}

.pp-control.pp-textarea {
    height: 76px;
    min-height: 76px;
    resize: vertical;
    line-height: 1.35;
}

.pp-output {
    margin-top: 9px;
    border: 1px solid #414956;
    border-radius: 5px;
    overflow: hidden;
}

.pp-output-title {
    background: #343b46;
    color: #fff;
    font-weight: 700;
    font-size: 10px;
    padding: 7px;
}

.pp-output textarea {
    display: block;
    box-sizing: border-box;
    width: 100%;
    height: 66px;
    resize: vertical;
    border: 0;
    background: #242932;
    color: #cbd2dc;
    padding: 7px;
    font: 11px Arial, sans-serif;
}

@media (max-width: 900px) {
    .pp-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media (max-width: 560px) {
    .pp-grid {
        grid-template-columns: 1fr;
    }
}
`;

function makeElement(tag, className, text) {
    const element = document.createElement(tag);

    if (className) {
        element.className = className;
    }

    if (text !== undefined) {
        element.textContent = text;
    }

    return element;
}

function widgetValueChanged(widget, node, value) {
    widget.value = value;

    if (typeof widget.callback === "function") {
        widget.callback(value, app.canvas, node);
    }

    node.setDirtyCanvas(true, true);
}

function makeControl(widget, node) {
    const wrap = makeElement("label", "pp-field");

    const label = makeElement(
        "span",
        "pp-label",
        widget.name.replace(/_/g, " ")
    );

    wrap.appendChild(label);

    const values = widget.options?.values;
    let control;

    // Dropdown controls
    if (Array.isArray(values)) {
        control = makeElement("select", "pp-control");

        for (const value of values) {
            const option = makeElement("option", "", String(value));
            option.value = String(value);
            control.appendChild(option);
        }

        control.value = String(widget.value ?? values[0] ?? "");

        control.addEventListener("change", () => {
            widgetValueChanged(widget, node, control.value);
        });
    }

    // Multiline text controls
    else if (widget.options?.multiline) {
        control = makeElement("textarea", "pp-control pp-textarea");
        control.value = String(widget.value ?? "");

        control.addEventListener("input", () => {
            widgetValueChanged(widget, node, control.value);
        });
    }

    // Number controls
    else if (widget.type === "number" || typeof widget.value === "number") {
        control = makeElement("input", "pp-control");
        control.type = "number";
        control.value = String(widget.value ?? 0);

        if (widget.options?.min !== undefined) {
            control.min = String(widget.options.min);
        }

        if (widget.options?.max !== undefined) {
            control.max = String(widget.options.max);
        }

        control.step = "1";

        control.addEventListener("change", () => {
            const parsed = Number(control.value);

            if (Number.isFinite(parsed)) {
                widgetValueChanged(widget, node, parsed);
            }
        });
    }

    // Regular text controls
    else {
        control = makeElement("input", "pp-control");
        control.type = "text";
        control.value = String(widget.value ?? "");

        control.addEventListener("change", () => {
            widgetValueChanged(widget, node, control.value);
        });
    }

    control.title = widget.name;
    wrap.appendChild(control);

    return wrap;
}

// Divide the original ComfyUI widgets into their named sections.
function buildSections(node) {
    const widgets = (node.widgets || []).filter(widget =>
        !String(widget.name || "").startsWith("moss_") &&
        widget.name !== "prompt_pilot_three_column_ui"
    );

    const starts = SECTIONS.map(section => ({
        ...section,
        index: widgets.findIndex(widget => widget.name === section.before),
    }))
    .filter(section => section.index >= 0)
    .sort((a, b) => a.index - b.index);

    return starts.map((section, index) => {
        const nextIndex = starts[index + 1]?.index ?? widgets.length;
        const sectionWidgets = widgets.slice(section.index, nextIndex);

        return {
            ...section,
            widgets: sectionWidgets,
        };
    });
}

function makeSection(section, node) {
    const box = makeElement("section", "pp-section");

    box.appendChild(
        makeElement("div", "pp-heading", section.title)
    );

    const fields = makeElement("div", "pp-fields");

    for (const widget of section.widgets) {
        fields.appendChild(makeControl(widget, node));
    }

    box.appendChild(fields);

    return box;
}

function makeOutputPanel(title, key) {
    const panel = makeElement("section", "pp-output");

    panel.appendChild(
        makeElement("div", "pp-output-title", title)
    );

    const area = makeElement("textarea", "");

    area.readOnly = true;
    area.dataset.outputKey = key;
    area.placeholder = "Output will appear here after the node runs.";

    panel.appendChild(area);

    return {
        panel,
        area,
    };
}

app.registerExtension({
    name: "PromptPilot.ThreeColumnLayout",

    nodeCreated(node) {
        if (node.comfyClass !== NODE_NAME || node.__promptPilotThreeColumn) {
            return;
        }

        node.__promptPilotThreeColumn = true;

        const sections = buildSections(node);

        const byTitle = new Map(
            sections.map(section => [section.title, section])
        );

        // Main interface
        const root = makeElement("div", "pp-root");

        const style = makeElement("style", "");
        style.textContent = CSS;
        root.appendChild(style);

        // TOP AREA: Text Encoder and Prompt Add On
        const top = makeElement("div", "pp-top");

        const textEncoderSection = byTitle.get("TEXT ENCODER");
        const promptAddonSection = byTitle.get("PROMPT ADD ON");

        if (textEncoderSection) {
            top.appendChild(makeSection(textEncoderSection, node));
        }

        if (promptAddonSection) {
            top.appendChild(makeSection(promptAddonSection, node));
        }

        root.appendChild(top);

        // THREE-COLUMN AREA
        const grid = makeElement("div", "pp-grid");

        for (const columnTitles of COLUMNS) {
            const column = makeElement("div", "pp-column");

            for (const title of columnTitles) {
                const section = byTitle.get(title);

                if (section) {
                    column.appendChild(makeSection(section, node));
                }
            }

            grid.appendChild(column);
        }

        root.appendChild(grid);

        // OUTPUT PANELS
        const outputA = makeOutputPanel(
            "ENHANCED PROMPT",
            "enhanced_prompt"
        );

        const outputB = makeOutputPanel(
            "SELECTIONS USED",
            "selections_used"
        );

        root.appendChild(outputA.panel);
        root.appendChild(outputB.panel);

        node.__promptPilotOutputs = [
            outputA.area,
            outputB.area,
        ];

        // Hide ALL original native widgets.
        // Keep their values attached to the node for serialization.
        for (const widget of node.widgets || []) {
            widget.hidden = true;
            widget.computeSize = () => [0, 0];
            widget.draw = () => {};
            widget.mouse = () => false;
            widget.last_y = -10000;
        }

        // Add the custom interface to ComfyUI.
        if (typeof node.addDOMWidget === "function") {
            const domWidget = node.addDOMWidget(
                "prompt_pilot_three_column_ui",
                "div",
                root,
                {
                    serialize: false,
                    hideOnZoom: false,
                }
            );

            domWidget.computeSize = function(width) {
                const height = Math.max(root.scrollHeight || 0, 360);
                return [width, height + 8];
            };

            // Move the interface to the beginning of the widget list.
            const index = node.widgets.indexOf(domWidget);

            if (index > 0) {
                node.widgets.splice(index, 1);
                node.widgets.unshift(domWidget);
            }
        } else {
            console.warn(
                "PromptPilot: This ComfyUI frontend does not support addDOMWidget."
            );

            return;
        }

        // Update output panels after the node executes.
        const originalIdeaWidget = (node.widgets || []).find(
            widget => widget.name === "idea"
        );

        if (originalIdeaWidget) {
            originalIdeaWidget.hidden = true;
            originalIdeaWidget.computeSize = () => [0, 0];
            originalIdeaWidget.draw = () => {};
            originalIdeaWidget.mouse = () => false;
        }

        // Update output panels after the node executes.
        const previousOnExecuted = node.onExecuted;

        node.onExecuted = function(message) {
            if (previousOnExecuted) {
                previousOnExecuted.call(this, message);
            }

            const values = message?.text;

            if (
                Array.isArray(values) &&
                this.__promptPilotOutputs
            ) {
                this.__promptPilotOutputs[0].value =
                    String(values[0] ?? "");

                this.__promptPilotOutputs[1].value =
                    String(values[1] ?? "");

                this.setDirtyCanvas(true, true);
            }
        };

        // Set node dimensions to match the custom interface.
        node.setSize([
            NODE_WIDTH,
            root.scrollHeight + 20,
        ]);

        node.setDirtyCanvas(true, true);
    },
});
