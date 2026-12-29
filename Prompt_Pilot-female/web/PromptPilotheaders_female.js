import { app } from "../../scripts/app.js";
import { api } from "../../scripts/api.js";

const NODE_NAME = "PromptPilot_F";
const NODE_WIDTH = 1180;

// Section headers are attached to the first widget in each section.
const SECTIONS = [
    { before: "text_encoder", title: "TEXT ENCODER" },
    { before: "idea", title: "PROMPT ADD ON" },

    { before: "genre_style", title: "CAMERA, COMPOSITION & IMAGE STYLE" },

    { before: "female_subject_framing", title: "FEMALE" },
    { before: "female_everyday_attire", title: "FEMALE OUTFITS - SELECT ONE" },
    { before: "female_outfit_coverage", title: "FEMALE OUTFIT COVERAGE" },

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
    ],
    [
        "GENERATION SETTINGS",
        "FEMALE",
    ],
    [
        "FEMALE OUTFITS - SELECT ONE",
        "FEMALE OUTFIT COVERAGE",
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
    position: relative;
    border: 1px solid #414956;
    border-radius: 5px;
    overflow: visible;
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

.pp-dropdown {
    position: relative;
    width: 100%;
    min-width: 0;
}

.pp-search {
    margin-bottom: 3px;
}

.pp-search::placeholder {
    color: #929ba8;
}

/* Floating dropdown popup */
.pp-dropdown-results {
    display: none;
    box-sizing: border-box;
    position: fixed !important;
    z-index: 2147483647 !important;
    max-height: 190px;
    overflow-y: auto;
    overflow-x: hidden;
    border: 1px solid #596575;
    border-radius: 4px;
    background: #202630 !important;
    opacity: 1 !important;
    box-shadow: 0 4px 12px rgba(0, 0, 0, .75);
    isolation: isolate;
}

.pp-dropdown-results.pp-open {
    display: block;
}

.pp-dropdown-option {
    display: block;
    box-sizing: border-box;
    width: 100%;
    padding: 6px 8px;
    color: #e6e9ed;
    background: #202630 !important;
    border: 0;
    border-bottom: 1px solid rgba(255, 255, 255, .08);
    text-align: left;
    font: 11px Arial, sans-serif;
    cursor: pointer;
    overflow-wrap: anywhere;
}

.pp-dropdown-option:hover,
.pp-dropdown-option:focus {
    outline: none;
    background: #3a4655 !important;
}

.pp-dropdown-empty {
    padding: 7px 8px;
    color: #aeb7c3;
    font: 11px Arial, sans-serif;
    background: #202630 !important;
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

/*
 * Update the ORIGINAL ComfyUI widget.
 * This is important because Python receives its values
 * from the original node widgets, not the visible HTML inputs.
 */
function widgetValueChanged(widget, node, value) {

    widget.value = value;

    if (typeof widget.callback === "function") {
        widget.callback(value, app.canvas, node);
    }

    // Tell ComfyUI that the graph has changed.
    if (node.graph && typeof node.graph.change === "function") {
        node.graph.change();
    }

    node.setDirtyCanvas(true, true);
}

/*
 * SEARCHABLE DROPDOWN
 */
function makeDropdown(widget, node, wrap) {

    const values = widget.options?.values;

    const dropdownValues = [
        ...new Set(values.map(value => String(value)))
    ];

    const dropdown = makeElement("div", "pp-dropdown");

    const search = makeElement("input", "pp-control pp-search");

    search.type = "text";
    search.placeholder = "Search dropdown options...";
    search.autocomplete = "off";

    search.setAttribute(
        "aria-label",
        `Search ${widget.name.replace(/_/g, " ")}`
    );

    const results = makeElement(
        "div",
        "pp-dropdown-results"
    );

    results.setAttribute("role", "listbox");

    // Popup lives outside the node layout.
    document.body.appendChild(results);

    let isOpen = false;

    let selecting = false;

    const getSelectedValue = () => {
        return String(widget.value ?? dropdownValues[0] ?? "");
    };

    search.value = getSelectedValue();

    /*
     * Position the floating popup relative to the search input.
     */
    const positionResults = () => {

        if (!isOpen || !search.isConnected) {
            return;
        }

        const rect = search.getBoundingClientRect();

        const availableBelow =
            window.innerHeight - rect.bottom - 8;

        const availableAbove = rect.top - 8;

        const showAbove =
            availableBelow < 120 &&
            availableAbove > availableBelow;

        const availableSpace = showAbove
            ? availableAbove
            : availableBelow;

        const popupHeight = Math.max(
            60,
            Math.min(190, availableSpace)
        );

        results.style.left = `${rect.left}px`;

        results.style.width = `${rect.width}px`;

        results.style.maxHeight = `${popupHeight}px`;

        results.style.top = showAbove
            ? `${rect.top - popupHeight}px`
            : `${rect.bottom - 3}px`;
    };

    const closeResults = (restoreValue = true) => {

        isOpen = false;

        results.classList.remove("pp-open");

        if (restoreValue) {
            search.value = getSelectedValue();
        }
    };

    /*
     * SELECT OPTION
     *
     * Update the original ComfyUI widget first.
     * Then close the popup.
     */
    const chooseValue = value => {

        selecting = true;

        search.value = value;

        widgetValueChanged(widget, node, value);

        closeResults(false);

        selecting = false;

        search.blur();

        search.value = getSelectedValue();
    };

    /*
     * Render matching options.
     */
    const renderOptions = (query = "") => {

        const normalizedQuery =
            query.trim().toLocaleLowerCase();

        const matches = dropdownValues.filter(value =>
            value.toLocaleLowerCase().includes(normalizedQuery)
        );

        results.replaceChildren();

        if (matches.length === 0) {

            results.appendChild(
                makeElement(
                    "div",
                    "pp-dropdown-empty",
                    "No matching options"
                )
            );

        } else {

            for (const value of matches) {

                const option = makeElement(
                    "button",
                    "pp-dropdown-option",
                    value
                );

                option.type = "button";

                option.setAttribute("role", "option");

                option.setAttribute(
                    "aria-selected",
                    String(value === getSelectedValue())
                );

                /*
                 * Use pointerdown rather than relying only
                 * on mousedown. Stop propagation so ComfyUI's
                 * canvas doesn't intercept the selection.
                 */
                option.addEventListener("pointerdown", event => {

                    event.preventDefault();

                    event.stopPropagation();

                    chooseValue(value);

                });

                results.appendChild(option);
            }
        }

        isOpen = true;

        results.classList.add("pp-open");

        requestAnimationFrame(positionResults);
    };

    /*
     * OPEN DROPDOWN
     */
    search.addEventListener("focus", () => {

        search.value = "";

        renderOptions("");

    });

    /*
     * SEARCH OPTIONS
     */
    search.addEventListener("input", () => {

        renderOptions(search.value);

    });

    /*
     * KEYBOARD CONTROLS
     */
    search.addEventListener("keydown", event => {

        if (event.key === "Escape") {

            event.preventDefault();

            closeResults(true);

            search.blur();

        } else if (event.key === "Enter") {

            event.preventDefault();

            const firstOption = results.querySelector(
                ".pp-dropdown-option"
            );

            if (firstOption) {
                chooseValue(firstOption.textContent);
            }

        } else if (event.key === "ArrowDown") {

            event.preventDefault();

            const firstOption = results.querySelector(
                ".pp-dropdown-option"
            );

            firstOption?.focus();

        }

    });

    /*
     * CLOSE WHEN SEARCH FIELD LOSES FOCUS
     */
    search.addEventListener("blur", () => {

        window.setTimeout(() => {

            if (!selecting) {
                closeResults(true);
            }

        }, 80);

    });

    /*
     * CLOSE WHEN CLICKING OUTSIDE
     */
    const outsideHandler = event => {

        if (
            !dropdown.contains(event.target) &&
            !results.contains(event.target)
        ) {
            closeResults(true);
        }

    };

    document.addEventListener(
        "pointerdown",
        outsideHandler,
        true
    );

    /*
     * KEEP POPUP ALIGNED WITH SEARCH INPUT
     */
    const handlePositionChange = () => {
        positionResults();
    };

    window.addEventListener(
        "scroll",
        handlePositionChange,
        true
    );

    window.addEventListener(
        "resize",
        handlePositionChange
    );

    dropdown.appendChild(search);

    wrap.appendChild(dropdown);

    // Keep references for cleanup and debugging.
    if (!node.__PromptPilot_FDropdowns) {
        node.__PromptPilot_FDropdowns = [];
    }

    node.__PromptPilot_FDropdowns.push({
        results,
        search,
        outsideHandler,
        handlePositionChange,
    });

    return search;
}

/*
 * CREATE CONTROL
 */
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

    let controlAlreadyAdded = false;

    // SEARCHABLE DROPDOWN
    if (Array.isArray(values)) {

        control = makeDropdown(widget, node, wrap);

        controlAlreadyAdded = true;
    }

    // MULTILINE TEXT
    else if (widget.options?.multiline) {

        control = makeElement(
            "textarea",
            "pp-control pp-textarea"
        );

        control.value = String(widget.value ?? "");

        control.addEventListener("input", () => {

            widgetValueChanged(
                widget,
                node,
                control.value
            );

        });
    }

    // NUMBER
    else if (
        widget.type === "number" ||
        typeof widget.value === "number"
    ) {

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

                widgetValueChanged(
                    widget,
                    node,
                    parsed
                );

            }

        });
    }

    // REGULAR TEXT
    else {

        control = makeElement("input", "pp-control");

        control.type = "text";

        control.value = String(widget.value ?? "");

        control.addEventListener("change", () => {

            widgetValueChanged(
                widget,
                node,
                control.value
            );

        });
    }

    control.title = widget.name;

    if (!controlAlreadyAdded) {
        wrap.appendChild(control);
    }

    if (node.__PromptPilot_FControls) {
        node.__PromptPilot_FControls[widget.name] = control;
    }

    return wrap;
}

/*
 * DIVIDE ORIGINAL WIDGETS INTO SECTIONS
 */
function buildSections(node) {

    const widgets = (node.widgets || []).filter(widget =>
        !String(widget.name || "").startsWith("moss_") &&
        widget.name !== "Prompt_Pilot_F_three_column_ui"
    );

    const starts = SECTIONS.map(section => ({
        ...section,

        index: widgets.findIndex(
            widget => widget.name === section.before
        ),

    }))
    .filter(section => section.index >= 0)
    .sort((a, b) => a.index - b.index);

    return starts.map((section, index) => {

        const nextIndex =
            starts[index + 1]?.index ?? widgets.length;

        return {
            ...section,
            widgets: widgets.slice(
                section.index,
                nextIndex
            ),
        };

    });
}

/*
 * CREATE SECTION
 */
function makeSection(section, node) {

    const box = makeElement("section", "pp-section");

    box.appendChild(
        makeElement("div", "pp-heading", section.title)
    );

    const fields = makeElement("div", "pp-fields");

    for (const widget of section.widgets) {

        fields.appendChild(
            makeControl(widget, node)
        );

    }

    box.appendChild(fields);

    return box;
}

/*
 * CREATE OUTPUT PANEL
 */
function makeOutputPanel(title, key) {

    const panel = makeElement("section", "pp-output");

    panel.appendChild(
        makeElement("div", "pp-output-title", title)
    );

    const area = makeElement("textarea", "");

    area.readOnly = true;

    area.dataset.outputKey = key;

    area.placeholder =
        "Output will appear here after the node runs.";

    panel.appendChild(area);

    return {
        panel,
        area,
    };
}

/*
 * REGISTER COMFYUI EXTENSION
 */
app.registerExtension({

    name: "PromptPilot_F.SectionHeaders",

    nodeCreated(node) {

        if (
            node.comfyClass !== NODE_NAME ||
            node.__PromptPilot_FThreeColumn
        ) {
            return;
        }

        node.__PromptPilot_FThreeColumn = true;
        node.__PromptPilot_FControls = {};

        const sections = buildSections(node);

        const byTitle = new Map(
            sections.map(section => [
                section.title,
                section,
            ])
        );

        // MAIN INTERFACE
        const root = makeElement("div", "pp-root");

        const style = makeElement("style", "");

        style.textContent = CSS;

        root.appendChild(style);

        // TOP AREA
        const top = makeElement("div", "pp-top");

        const textEncoderSection =
            byTitle.get("TEXT ENCODER");

        const promptAddonSection =
            byTitle.get("PROMPT ADD ON");

        if (textEncoderSection) {

            top.appendChild(
                makeSection(textEncoderSection, node)
            );

        }

        if (promptAddonSection) {

            top.appendChild(
                makeSection(promptAddonSection, node)
            );

        }

        root.appendChild(top);

        // THREE-COLUMN AREA
        const grid = makeElement("div", "pp-grid");

        for (const columnTitles of COLUMNS) {

            const column = makeElement("div", "pp-column");

            for (const title of columnTitles) {

                const section = byTitle.get(title);

                if (section) {

                    column.appendChild(
                        makeSection(section, node)
                    );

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

        // IMPORTANT:
        // Use the SAME property name in onExecuted below.
        node.__promptPilot_FOutputs = [
            outputA.area,
            outputB.area,
        ];

        // HIDE ORIGINAL NATIVE WIDGETS.
        // Keep original widgets and values intact.
        for (const widget of node.widgets || []) {

            widget.hidden = true;

            widget.computeSize = () => [0, 0];

            widget.draw = () => {};

            widget.mouse = () => false;

            widget.last_y = -10000;

        }

        // ADD CUSTOM INTERFACE
        if (typeof node.addDOMWidget === "function") {

            const domWidget = node.addDOMWidget(
                "Prompt_Pilot_three_column_ui",
                "div",
                root,
                {
                    serialize: false,
                    hideOnZoom: false,
                }
            );

            domWidget.computeSize = function(width) {

                const height = Math.max(
                    root.scrollHeight || 0,
                    360
                );

                return [width, height + 8];

            };

            // Move interface to beginning of widget list.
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

        // HIDE ORIGINAL IDEA WIDGET
        const originalIdeaWidget = (node.widgets || []).find(
            widget => widget.name === "idea"
        );

        if (originalIdeaWidget) {

            originalIdeaWidget.hidden = true;

            originalIdeaWidget.computeSize = () => [0, 0];

            originalIdeaWidget.draw = () => {};

            originalIdeaWidget.mouse = () => false;

        }

        /*
         * UPDATE OUTPUTS AFTER NODE EXECUTES.
         *
         * Python returns:
         * ui: { text: [enhanced_prompt, selections_used] }
         */
        const previousOnExecuted = node.onExecuted;

        node.onExecuted = function(message) {

            if (previousOnExecuted) {

                previousOnExecuted.call(this, message);

            }

            const values = message?.text;

            // FIXED: Match the property name assigned above.
            if (
                Array.isArray(values) &&
                this.__promptPilot_FOutputs
            ) {

                this.__promptPilot_FOutputs[0].value =
                    String(values[0] ?? "");

                this.__promptPilot_FOutputs[1].value =
                    String(values[1] ?? "");

                this.setDirtyCanvas(true, true);

            }

        };

        // SET NODE DIMENSIONS
        node.setSize([
            NODE_WIDTH,
            root.scrollHeight + 20,
        ]);

        node.setDirtyCanvas(true, true);

        // Re-check any image nodes already present in the graph.
        window.setTimeout(() => {
            for (const graphNode of (app.graph?._nodes || [])) {
                if (graphNode.comfyClass === "LoadImage") {
                    restorePromptPilotFromLoadImage(graphNode);
                }
            }
        }, 250);

    },
});


/*
 * Read PromptPilot metadata from a PNG selected in a standard ComfyUI
 * Load Image node, then restore the matching PromptPilot node widgets.
 * The saver writes an uncompressed PNG tEXt chunk named "PromptPilot".
 */
function readPngTextChunks(buffer) {
    const bytes = new Uint8Array(buffer);
    const view = new DataView(buffer);
    const decoder = new TextDecoder("latin1");
    const result = {};
    if (bytes.length < 8) return result;

    let offset = 8;
    while (offset + 12 <= bytes.length) {
        const length = view.getUint32(offset);
        const type = decoder.decode(bytes.subarray(offset + 4, offset + 8));
        const dataStart = offset + 8;
        const dataEnd = dataStart + length;
        if (dataEnd + 4 > bytes.length) break;

        if (type === "tEXt") {
            const chunk = bytes.subarray(dataStart, dataEnd);
            const separator = chunk.indexOf(0);
            if (separator >= 0) {
                const key = decoder.decode(chunk.subarray(0, separator));
                const value = decoder.decode(chunk.subarray(separator + 1));
                result[key] = value;
            }
        }
        offset = dataEnd + 4;
        if (type === "IEND") break;
    }
    return result;
}

async function restorePromptPilotFromLoadImage(loadNode) {
    const imageWidget = (loadNode.widgets || []).find(w => w.name === "image");
    const filename = imageWidget?.value;
    if (!filename || typeof filename !== "string" || !filename.toLowerCase().endsWith(".png")) return;

    try {
        const url = `/view?filename=${encodeURIComponent(filename)}&type=input`;
        const response = await api.fetchApi(url);
        if (!response.ok) return;
        const chunks = readPngTextChunks(await response.arrayBuffer());
        if (!chunks.PromptPilot) return;

        const metadata = JSON.parse(chunks.PromptPilot);
        if (metadata.format !== "PromptPilot_F" || !metadata.choices) return;

        const graphNodes = app.graph?._nodes || [];
        const promptNode = graphNodes.find(n => n.comfyClass === NODE_NAME);
        if (!promptNode) {
            console.warn("PromptPilot: PNG metadata found, but no PromptPilot F node is in this graph.");
            return;
        }

        const values = {
            text_encoder: metadata.text_encoder,
            type: metadata.type,
            idea: metadata.idea,
            creative_randomness: metadata.creative_randomness,
            max_length: metadata.max_length,
            seed: metadata.seed,
            ...metadata.choices,
        };

        for (const [name, value] of Object.entries(values)) {
            const widget = (promptNode.widgets || []).find(w => w.name === name);
            if (!widget || value === undefined || value === null) continue;
            widgetValueChanged(widget, promptNode, value);
            const visibleControl = promptNode.__PromptPilot_FControls?.[name];
            if (visibleControl) visibleControl.value = String(value);
        }

        promptNode.setDirtyCanvas(true, true);
        console.info("PromptPilot: selections restored from PNG metadata.");
    } catch (error) {
        console.warn("PromptPilot: could not restore selections from PNG metadata.", error);
    }
}

app.registerExtension({
    name: "PromptPilot_F.MetadataRestore",
    nodeCreated(node) {
        if (node.comfyClass !== "LoadImage" || node.__PromptPilotMetadataHooked) return;
        node.__PromptPilotMetadataHooked = true;

        const imageWidget = (node.widgets || []).find(w => w.name === "image");
        if (!imageWidget) return;

        const previousCallback = imageWidget.callback;
        imageWidget.callback = function(value, ...args) {
            const result = previousCallback?.call(this, value, ...args);
            window.setTimeout(() => restorePromptPilotFromLoadImage(node), 150);
            return result;
        };

        // Also inspect an image that was already selected when the node was created.
        window.setTimeout(() => restorePromptPilotFromLoadImage(node), 500);
    },
});
