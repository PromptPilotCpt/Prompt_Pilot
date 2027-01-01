import { app } from "../../scripts/app.js";
import { api } from "../../scripts/api.js";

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
.ppc-root {
    box-sizing: border-box;
    width: 100%;
    padding: 8px;
    background: var(--comfy-menu-bg, #20242b);
    color: var(--input-text, #ddd);
    font: 12px Arial, sans-serif;
}

.ppc-top {
    display: flex;
    flex-direction: column;
    gap: 8px;
    margin-bottom: 9px;
}

.ppc-grid {
    display: grid;
    grid-template-columns: repeat(var(--pp-columns, 4), minmax(0, 1fr));
    gap: 8px;
    align-items: start;
    width: 100%;
}

.ppc-column {
    min-width: 0;
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.ppc-section {
    min-width: 0;
    position: relative;
    border: 1px solid #414956;
    border-radius: 5px;
    overflow: visible;
    background: rgba(0, 0, 0, .12);
}

.ppc-heading {
    box-sizing: border-box;
    background: #343b46;
    color: #fff;
    font-weight: 700;
    font-size: 10px;
    line-height: 1.3;
    padding: 7px 6px;
    overflow-wrap: anywhere;
}

.ppc-fields {
    padding: 5px;
    display: flex;
    flex-direction: column;
    gap: 5px;
}

.ppc-field {
    min-width: 0;
    display: flex;
    flex-direction: column;
    gap: 3px;
}

.ppc-field.ppc-active .ppc-control,
.ppc-field.ppc-active .ppc-search {
    background: #353c48;
    border-color: #6b8cce;
    color: #f0f4fa;
}

.ppc-field.ppc-active .ppc-label {
    color: #d0daf0;
    font-weight: 600;
}

.ppc-field.ppc-active .ppc-nav-btn {
    background: #353c48;
    border-color: #6b8cce;
    color: #e0e8f5;
}

.ppc-field.ppc-active .ppc-nav-btn:hover {
    background: #3f4a5c;
}

.ppc-label {
    font-size: 10px;
    color: #aeb7c3;
    overflow-wrap: anywhere;
}

.ppc-control {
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

.ppc-control:focus {
    outline: 1px solid #7c9bc5;
    border-color: #7c9bc5;
}

.ppc-dropdown {
    position: relative;
    width: 100%;
    min-width: 0;
}

.ppc-dropdown-nav {
    display: flex;
    gap: 4px;
    margin-top: 3px;
}

.ppc-nav-btn {
    box-sizing: border-box;
    flex: 0 0 28px;
    height: 24px;
    border: 1px solid #454d59;
    border-radius: 4px;
    background: #292e36;
    color: #c5cdd8;
    font-size: 12px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    user-select: none;
}

.ppc-nav-btn:hover {
    background: #3a4655;
    border-color: #7c9bc5;
    color: #fff;
}

.ppc-nav-btn:active {
    background: #2f3845;
}

.ppc-search {
    margin-bottom: 3px;
}

.ppc-search::placeholder {
    color: #929ba8;
}

/* Floating dropdown popup */
.ppc-dropdown-results {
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

.ppc-dropdown-results.ppc-open {
    display: block;
}

.ppc-dropdown-option {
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

.ppc-dropdown-option:hover,
.ppc-dropdown-option:focus {
    outline: none;
    background: #3a4655 !important;
}

.ppc-dropdown-empty {
    padding: 7px 8px;
    color: #aeb7c3;
    font: 11px Arial, sans-serif;
    background: #202630 !important;
}

.ppc-control.ppc-textarea {
    height: 76px;
    min-height: 76px;
    resize: vertical;
    line-height: 1.35;
}

.ppc-output {
    margin-top: 9px;
    border: 1px solid #414956;
    border-radius: 5px;
    overflow: hidden;
}

.ppc-output-title {
    background: #343b46;
    color: #fff;
    font-weight: 700;
    font-size: 10px;
    padding: 7px;
}

.ppc-output textarea {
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

@media (max-width: 1100px) {
    .ppc-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media (max-width: 700px) {
    .ppc-grid {
        grid-template-columns: 1fr;
    }
}
`;

// Make every visible control match its real widget value.
function forceNodeUIRefresh(node) {
    for (const control of Object.values(node?.__PromptPilot_MossControls ?? {})) {
        control.__mossSync?.();
    }
    node?.setDirtyCanvas(true, true);
}

// Fill the two output boxes and remember the text with the workflow.
function setMossOutputs(node, prompt, selections) {
    const [promptOut, selectionsOut] = node.__promptPilotOutputs ?? [];
    if (!promptOut || !selectionsOut) return;

    promptOut.value = String(prompt ?? "");
    selectionsOut.value = String(selections ?? "");

    node.properties ??= {};
    node.properties.Prompt_Pilot = promptOut.value;
    node.properties.moss_selections_used = selectionsOut.value;

    node.setDirtyCanvas(true, true);
}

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

    const dropdown = makeElement("div", "ppc-dropdown");

    const search = makeElement("input", "ppc-control ppc-search");

    search.type = "text";
    search.placeholder = "Search dropdown options...";
    search.autocomplete = "off";

    search.setAttribute(
        "aria-label",
        `Search ${widget.name.replace(/_/g, " ")}`
    );

    const results = makeElement(
        "div",
        "ppc-dropdown-results"
    );

    results.setAttribute("role", "listbox");

    document.body.appendChild(results);

    let isOpen = false;
    let selecting = false;

    const getSelectedValue = () => {
        return String(widget.value ?? dropdownValues[0] ?? "");
    };

    // ---------- visual active state ----------
    const updateActiveState = () => {
        const isActive = getSelectedValue() !== "none";
        wrap.classList.toggle("ppc-active", isActive);
    };

    search.value = getSelectedValue();
    updateActiveState();          // set initial state

    // ---------- Navigation helpers ----------
    const getCurrentIndex = () => {
        const current = getSelectedValue();
        const idx = dropdownValues.indexOf(current);
        return idx === -1 ? 0 : idx;
    };

    const goToIndex = (index) => {
        if (dropdownValues.length === 0) return;

        if (index < 0) index = dropdownValues.length - 1;
        if (index >= dropdownValues.length) index = 0;

        const value = dropdownValues[index];
        chooseValue(value);
    };

    const goPrev = () => goToIndex(getCurrentIndex() - 1);
    const goNext = () => goToIndex(getCurrentIndex() + 1);

    // ---------- Popup logic ----------
    const positionResults = () => {
        if (!isOpen || !search.isConnected) return;

        const rect = search.getBoundingClientRect();
        const availableBelow = window.innerHeight - rect.bottom - 8;
        const availableAbove = rect.top - 8;
        const showAbove = availableBelow < 120 && availableAbove > availableBelow;
        const availableSpace = showAbove ? availableAbove : availableBelow;
        const popupHeight = Math.max(60, Math.min(190, availableSpace));

        results.style.left = `${rect.left}px`;
        results.style.width = `${rect.width}px`;
        results.style.maxHeight = `${popupHeight}px`;
        results.style.top = showAbove
            ? `${rect.top - popupHeight}px`
            : `${rect.bottom - 3}px`;
    };

    const closeResults = (restoreValue = true) => {
        isOpen = false;
        results.classList.remove("ppc-open");
        if (restoreValue) {
            search.value = getSelectedValue();
            updateActiveState();
        }
    };

    const chooseValue = value => {
        selecting = true;
        search.value = value;
        widgetValueChanged(widget, node, value);
        updateActiveState();          // update highlight
        closeResults(false);
        selecting = false;
        search.blur();
        search.value = getSelectedValue();
    };

    const renderOptions = (query = "") => {
        const normalizedQuery = query.trim().toLocaleLowerCase();
        const matches = dropdownValues.filter(value =>
            value.toLocaleLowerCase().includes(normalizedQuery)
        );

        results.replaceChildren();

        if (matches.length === 0) {
            results.appendChild(
                makeElement("div", "ppc-dropdown-empty", "No matching options")
            );
        } else {
            for (const value of matches) {
                const option = makeElement("button", "ppc-dropdown-option", value);
                option.type = "button";
                option.setAttribute("role", "option");
                option.setAttribute("aria-selected", String(value === getSelectedValue()));

                option.addEventListener("pointerdown", event => {
                    event.preventDefault();
                    event.stopPropagation();
                    chooseValue(value);
                });

                results.appendChild(option);
            }
        }

        isOpen = true;
        results.classList.add("ppc-open");
        requestAnimationFrame(positionResults);
    };

    // Events
    search.addEventListener("focus", () => {
        search.value = "";
        renderOptions("");
    });

    search.addEventListener("input", () => {
        renderOptions(search.value);
    });

    search.addEventListener("keydown", event => {
        if (event.key === "Escape") {
            event.preventDefault();
            closeResults(true);
            search.blur();
        } else if (event.key === "Enter") {
            event.preventDefault();
            const firstOption = results.querySelector(".ppc-dropdown-option");
            if (firstOption) chooseValue(firstOption.textContent);
        } else if (event.key === "ArrowDown") {
            event.preventDefault();
            const firstOption = results.querySelector(".ppc-dropdown-option");
            firstOption?.focus();
        } else if (event.key === "ArrowLeft") {
            event.preventDefault();
            goPrev();
        } else if (event.key === "ArrowRight") {
            event.preventDefault();
            goNext();
        }
    });

    search.addEventListener("blur", () => {
        window.setTimeout(() => {
            if (!selecting) closeResults(true);
        }, 80);
    });

    const outsideHandler = event => {
        if (!dropdown.contains(event.target) && !results.contains(event.target)) {
            closeResults(true);
        }
    };

    document.addEventListener("pointerdown", outsideHandler, true);

    const handlePositionChange = () => positionResults();
    window.addEventListener("scroll", handlePositionChange, true);
    window.addEventListener("resize", handlePositionChange);

    // ---------- Build the UI ----------
    dropdown.appendChild(search);

    // Previous / Next buttons
    const nav = makeElement("div", "ppc-dropdown-nav");

    const prevBtn = makeElement("button", "ppc-nav-btn", "◀");
    prevBtn.type = "button";
    prevBtn.title = "Previous option";
    prevBtn.addEventListener("click", (e) => {
        e.preventDefault();
        e.stopPropagation();
        goPrev();
    });

    const nextBtn = makeElement("button", "ppc-nav-btn", "▶");
    nextBtn.type = "button";
    nextBtn.title = "Next option";
    nextBtn.addEventListener("click", (e) => {
        e.preventDefault();
        e.stopPropagation();
        goNext();
    });

    nav.appendChild(prevBtn);
    nav.appendChild(nextBtn);
    dropdown.appendChild(nav);

    wrap.appendChild(dropdown);

    if (!node.__PromptPilot_MossDropdowns) {
        node.__PromptPilot_MossDropdowns = [];
    }

    node.__PromptPilot_MossDropdowns.push({
        results,
        search,
        outsideHandler,
        handlePositionChange,
    });

    // Re-read the widget value and re-apply the highlight.
    search.__mossSync = () => {
        if (document.activeElement !== search) search.value = getSelectedValue();
        updateActiveState();
    };

    return search;
}

/*
 * CREATE CONTROL
 */
function makeControl(widget, node) {

    const wrap = makeElement("label", "ppc-field");

    const label = makeElement(
        "span",
        "ppc-label",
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
            "ppc-control ppc-textarea"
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

        control = makeElement("input", "ppc-control");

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

        control = makeElement("input", "ppc-control");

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

    if (!Array.isArray(values)) {
        control.__mossSync = () => { control.value = String(widget.value ?? ""); };
    }

    if (!controlAlreadyAdded) {
        wrap.appendChild(control);
    }

    if (!node.__PromptPilot_MossControls) node.__PromptPilot_MossControls = {};
    node.__PromptPilot_MossControls[widget.name] = control;
    return wrap;
}

/*
 * DIVIDE ORIGINAL WIDGETS INTO SECTIONS
 */
function buildSections(node) {

    const widgets = (node.widgets || []).filter(widget =>
        !String(widget.name || "").startsWith("moss_") &&
        widget.name !== "Moss_Prompt_Enhancer_three_column_ui"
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

    const box = makeElement("section", "ppc-section");

    box.appendChild(
        makeElement("div", "ppc-heading", section.title)
    );

    const fields = makeElement("div", "ppc-fields");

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

    const panel = makeElement("section", "ppc-output");

    panel.appendChild(
        makeElement("div", "ppc-output-title", title)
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

    name: "PromptPilot.SectionHeaders",

    nodeCreated(node) {

        if (
            node.comfyClass !== NODE_NAME ||
            node.__PromptPilot_PromptPilotThreeColumn
        ) {
            return;
        }

        node.__PromptPilot_PromptPilotThreeColumn = true;

        const sections = buildSections(node);

        const byTitle = new Map(
            sections.map(section => [
                section.title,
                section,
            ])
        );

        // MAIN INTERFACE
        const root = makeElement("div", "ppc-root");

        const style = makeElement("style", "");

        style.textContent = CSS;

        root.appendChild(style);

        // TOP AREA
        const top = makeElement("div", "ppc-top");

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

        // MULTI-COLUMN AREA
        const grid = makeElement("div", "ppc-grid");
        grid.style.setProperty("--pp-columns", COLUMNS.length);

        for (const columnTitles of COLUMNS) {

            const column = makeElement("div", "ppc-column");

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
        node.__promptPilotOutputs = [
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
                "Moss_Prompt_Enhancer_three_column_ui",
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
                this.__promptPilotOutputs
            ) {

                setMossOutputs(this, values[0], values[1]);

            }

        };

        // REFRESH THE CUSTOM UI AFTER SAVED VALUES ARE RESTORED.
        const previousOnConfigure = node.onConfigure;

        node.onConfigure = function(...args) {

            previousOnConfigure?.apply(this, args);

            const saved = this.properties ?? {};
            setMossOutputs(
                this,
                saved.Prompt_Pilot,
                saved.moss_selections_used
            );

            requestAnimationFrame(() => forceNodeUIRefresh(this));

        };

        // SET NODE DIMENSIONS
        node.setSize([
            NODE_WIDTH,
            root.scrollHeight + 20,
        ]);

        node.setDirtyCanvas(true, true);

    },
});


// Read the "PromptPilot" entry written by the save node (tEXt or iTXt).
function readMossPngMetadata(buffer) {
    const bytes = new Uint8Array(buffer);
    const signature = [137, 80, 78, 71, 13, 10, 26, 10];
    if (signature.some((value, index) => bytes[index] !== value)) return null;
    const latin1 = new TextDecoder("latin1");
    const view = new DataView(buffer);
    let offset = 8;
    while (offset + 12 <= bytes.length) {
        const length = view.getUint32(offset);
        const type = latin1.decode(bytes.subarray(offset + 4, offset + 8));
        const end = offset + 8 + length;
        if (end + 4 > bytes.length || type === "IEND") break;
        if (type === "tEXt" || type === "iTXt") {
            const chunk = bytes.subarray(offset + 8, end);
            const split = chunk.indexOf(0);
            if (split >= 0 && latin1.decode(chunk.subarray(0, split)) === "PromptPilot") {
                let text;
                if (type === "tEXt") {
                    text = latin1.decode(chunk.subarray(split + 1));
                } else {
                    if (chunk[split + 1] !== 0) return null; // compressed: not written by this node
                    const language = chunk.indexOf(0, split + 3);
                    const translated = chunk.indexOf(0, language + 1);
                    text = new TextDecoder("utf-8").decode(chunk.subarray(translated + 1));
                }
                try { return JSON.parse(text); } catch (_) { return null; }
            }
        }
        offset = end + 4;
    }
    return null;
}

const isOwnMetadata = m => m?.format === "PromptPilot";

function applyMetadata(promptNode, metadata) {
    const values = {
        text_encoder: metadata.text_encoder,
        type: metadata.type,
        idea: metadata.idea,
        creative_randomness: metadata.creative_randomness,
        max_length: metadata.max_length,
        seed: metadata.seed,
        ...(metadata.choices || {}),
    };

    // ---------- 1. Update real widgets ----------
    for (const [name, value] of Object.entries(values)) {
        if (value === undefined || value === null) continue;
        const widget = (promptNode.widgets || []).find(w => w.name === name);
        if (widget) {
            widgetValueChanged(widget, promptNode, value);
        }
    }

    // ---------- 2. Update the visible controls and outputs ----------
    forceNodeUIRefresh(promptNode);

    setMossOutputs(promptNode, metadata.enhanced_prompt, metadata.selections_used);
}

async function restoreMossFromLoadImage(loadNode) {
    try {
        const imageWidget = (loadNode.widgets || []).find(w => w.name === "image");
        const imageName = imageWidget?.value;
        if (!imageName) return;

        console.log("Prompt Pilot: Restoring from →", imageName);

        let response = await api.fetchApi(`/view?filename=${encodeURIComponent(imageName)}&type=input`);
        if (!response.ok) {
            response = await api.fetchApi(`/view?filename=${encodeURIComponent(imageName)}&type=output`);
        }
        if (!response.ok) {
            console.warn("Prompt Pilot Could not fetch image");
            return;
        }

        const metadata = readMossPngMetadata(await response.arrayBuffer());
        if (!isOwnMetadata(metadata)) {
            console.log("Prompt Pilot No MOSS metadata found");
            return;
        }

        console.log("MOSS: Metadata loaded", metadata);

        const promptNode = app.graph?._nodes?.find(
            n => n.comfyClass === NODE_NAME && n.__PromptPilot_PromptPilotThreeColumn
        );
        if (!promptNode) {
            console.warn("Prompt Pilot node not found");
            return;
        }

        applyMetadata(promptNode, metadata);

        console.log("MOSS: Visual restore complete");

    } catch (err) {
        console.error("MOSS restore failed:", err);
    }
}
app.registerExtension({
    name: "PromptPilot.MetadataRestore",
    nodeCreated(node) {
        if (node.comfyClass !== "LoadImage" || node.__PromptPilot_MossMetadataRestoreHooked) return;
        node.__PromptPilot_MossMetadataRestoreHooked = true;

        const imageWidget = (node.widgets || []).find(w => w.name === "image");
        if (!imageWidget) return;

        const previousCallback = imageWidget.callback;

        imageWidget.callback = function (value, canvas, owner) {
            if (previousCallback) previousCallback.call(this, value, canvas, owner);

            // Multiple attempts with increasing delay
            setTimeout(() => restoreMossFromLoadImage(node), 200);
            setTimeout(() => restoreMossFromLoadImage(node), 600);
            setTimeout(() => restoreMossFromLoadImage(node), 1200);
        };
    },
});

// Show the outputs when a generated image is dropped onto the canvas.
app.registerExtension({
    name: "PromptPilot.DroppedImageOutputs",
    setup() {
        const originalHandleFile = app.handleFile;

        app.handleFile = async function (file, ...args) {
            let metadata = null;
            try {
                if (file?.type === "image/png") {
                    metadata = readMossPngMetadata(await file.arrayBuffer());
                }
            } catch (err) {
                console.warn("MOSS: Could not read dropped image", err);
            }

            // Let ComfyUI load the workflow first.
            const result = await originalHandleFile.call(this, file, ...args);

            if (isOwnMetadata(metadata)) {
                const node = app.graph?._nodes?.find(n => n.comfyClass === NODE_NAME);
                if (node) applyMetadata(node, metadata);
            }

            return result;
        };
    },
});