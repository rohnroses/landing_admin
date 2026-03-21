const ENTITY_CONFIG = {
    images: {
        label: "Images",
        title: "Manage image records",
        description: "Key-value store for image links and local asset paths.",
        path: "/images/",
        idField: "id",
        fields: [
            { name: "key", label: "Key", type: "text", required: true },
            { name: "link", label: "Link", type: "text" },
        ],
        columns: ["id", "key", "link"],
    },
    sections: {
        label: "Sections",
        title: "Manage text sections",
        description: "Editable text content for landing sections.",
        path: "/sections/",
        idField: "id",
        fields: [
            { name: "key", label: "Key", type: "text", required: true },
            { name: "tag", label: "Tag", type: "text" },
            { name: "heading", label: "Heading", type: "text" },
            { name: "description", label: "Description", type: "textarea" },
        ],
        columns: ["id", "key", "tag", "heading", "description"],
    },
    "stat-cards": {
        label: "Stat Cards",
        title: "Manage statistic cards",
        description: "Numbers, logos and ordering for landing metrics.",
        path: "/stat-cards/",
        idField: "id",
        fields: [
            { name: "number", label: "Number", type: "text" },
            { name: "description", label: "Description", type: "text" },
            { name: "logo_url", label: "Logo URL", type: "text" },
            { name: "logo_alt", label: "Logo Alt", type: "text" },
            { name: "sort_order", label: "Sort Order", type: "number", defaultValue: 0 },
            { name: "is_active", label: "Active", type: "checkbox", defaultValue: true },
        ],
        columns: ["id", "number", "description", "sort_order", "is_active"],
    },
    "case-cards": {
        label: "Case Cards",
        title: "Manage case cards",
        description: "Portfolio case cards with nested feature list in JSON format.",
        path: "/case-cards/",
        idField: "id",
        fields: [
            { name: "image_url", label: "Image URL", type: "text" },
            { name: "project_type", label: "Project Type", type: "text" },
            { name: "logo_url", label: "Logo URL", type: "text" },
            { name: "logo_alt", label: "Logo Alt", type: "text" },
            { name: "heading", label: "Heading", type: "text" },
            { name: "description", label: "Description", type: "textarea" },
            { name: "link_text", label: "Link Text", type: "text" },
            { name: "link_url", label: "Link URL", type: "text" },
            { name: "sort_order", label: "Sort Order", type: "number", defaultValue: 0 },
            { name: "is_active", label: "Active", type: "checkbox", defaultValue: true },
            {
                name: "features",
                label: "Features JSON",
                type: "json",
                defaultValue: [],
                helpText: 'Array of objects like [{"text":"Feature","sort_order":0}]',
            },
        ],
        columns: ["id", "heading", "project_type", "sort_order", "is_active", "features"],
    },
    "case-features": {
        label: "Case Features",
        title: "Manage case features",
        description: "Features connected to a case card by case_id.",
        path: "/case-features/",
        idField: "id",
        fields: [
            { name: "case_id", label: "Case ID", type: "text", required: true },
            { name: "text", label: "Text", type: "text" },
            { name: "sort_order", label: "Sort Order", type: "number", defaultValue: 0 },
        ],
        columns: ["id", "case_id", "text", "sort_order"],
    },
    partners: {
        label: "Partners",
        title: "Manage partners ticker",
        description: "Ticker items shown in the partners strip.",
        path: "/partners/",
        idField: "id",
        fields: [
            { name: "text", label: "Text", type: "text" },
            { name: "sort_order", label: "Sort Order", type: "number", defaultValue: 0 },
            { name: "is_active", label: "Active", type: "checkbox", defaultValue: true },
        ],
        columns: ["id", "text", "sort_order", "is_active"],
    },
    "social-networks": {
        label: "Social Networks",
        title: "Manage social links",
        description: "Footer or contact links with labels and order.",
        path: "/social-networks/",
        idField: "id",
        fields: [
            { name: "platform", label: "Platform", type: "text" },
            { name: "label", label: "Label", type: "text" },
            { name: "url", label: "URL", type: "text" },
            { name: "sort_order", label: "Sort Order", type: "number", defaultValue: 0 },
            { name: "is_active", label: "Active", type: "checkbox", defaultValue: true },
        ],
        columns: ["id", "platform", "label", "url", "sort_order", "is_active"],
    },
};

const state = {
    activeEntity: "images",
    records: [],
    editingId: null,
};

const elements = {
    nav: document.querySelector("#entity-nav"),
    routeList: document.querySelector("#route-list"),
    eyebrow: document.querySelector("#entity-eyebrow"),
    title: document.querySelector("#entity-title"),
    description: document.querySelector("#entity-description"),
    form: document.querySelector("#entity-form"),
    recordId: document.querySelector("#record-id"),
    fields: document.querySelector("#dynamic-fields"),
    submitButton: document.querySelector("#submit-button"),
    cancelButton: document.querySelector("#cancel-button"),
    refreshButton: document.querySelector("#refresh-button"),
    formModeBadge: document.querySelector("#form-mode-badge"),
    tableHeadRow: document.querySelector("#table-head-row"),
    tableBody: document.querySelector("#table-body"),
    tableMeta: document.querySelector("#table-meta"),
    feedback: document.querySelector("#feedback"),
    statusBadge: document.querySelector("#status-badge"),
};

function currentConfig() {
    return ENTITY_CONFIG[state.activeEntity];
}

function setStatus(text) {
    elements.statusBadge.textContent = text;
}

function escapeHtml(value) {
    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#39;");
}

function showFeedback(message, type = "success") {
    elements.feedback.hidden = false;
    elements.feedback.className = `feedback is-${type}`;
    elements.feedback.textContent = message;
}

function clearFeedback() {
    elements.feedback.hidden = true;
    elements.feedback.className = "feedback";
    elements.feedback.textContent = "";
}

function prettifyKey(value) {
    return value.replaceAll("_", " ");
}

function createFieldMarkup(field) {
    const label = escapeHtml(field.label);
    const name = escapeHtml(field.name);
    const helpText = field.helpText ? `<p class="help-text">${escapeHtml(field.helpText)}</p>` : "";

    if (field.type === "textarea" || field.type === "json") {
        return `
            <label class="field">
                <span>${label}</span>
                <textarea name="${name}" data-type="${field.type}" ${field.required ? "required" : ""}></textarea>
                ${helpText}
            </label>
        `;
    }

    if (field.type === "checkbox") {
        return `
            <label class="field">
                <span>${label}</span>
                <span class="field-checkbox">
                    <input name="${name}" type="checkbox" data-type="checkbox">
                    <strong>Enabled</strong>
                </span>
                ${helpText}
            </label>
        `;
    }

    const inputType = field.type === "number" ? "number" : "text";
    return `
        <label class="field">
            <span>${label}</span>
            <input
                name="${name}"
                type="${inputType}"
                data-type="${escapeHtml(field.type)}"
                ${field.required ? "required" : ""}
            >
            ${helpText}
        </label>
    `;
}

function renderNav() {
    elements.nav.innerHTML = Object.entries(ENTITY_CONFIG)
        .map(([key, config]) => {
            const activeClass = key === state.activeEntity ? "is-active" : "";
            return `<button class="nav-link ${activeClass}" type="button" data-entity="${key}">${escapeHtml(config.label)}</button>`;
        })
        .join("");
}

function renderEntityMeta() {
    const config = currentConfig();
    elements.eyebrow.textContent = config.label;
    elements.title.textContent = config.title;
    elements.description.textContent = config.description;
    elements.routeList.textContent = [
        `GET ${config.path}`,
        `GET ${config.path}{id}`,
        `POST ${config.path}`,
        `PATCH ${config.path}{id}`,
        `DELETE ${config.path}{id}`,
    ].join("\n");
}

function renderForm() {
    const config = currentConfig();
    elements.fields.innerHTML = config.fields.map(createFieldMarkup).join("");
    resetForm();
}

function setFieldValue(field, value) {
    const input = elements.form.elements.namedItem(field.name);
    if (!input) {
        return;
    }

    if (field.type === "checkbox") {
        input.checked = Boolean(value);
        return;
    }

    if (field.type === "json") {
        input.value = JSON.stringify(value ?? field.defaultValue ?? [], null, 2);
        return;
    }

    input.value = value ?? "";
}

function resetForm() {
    const config = currentConfig();
    state.editingId = null;
    elements.recordId.value = "";
    elements.form.reset();

    for (const field of config.fields) {
        const defaultValue = field.defaultValue;
        if (defaultValue !== undefined) {
            setFieldValue(field, defaultValue);
        } else if (field.type === "json") {
            setFieldValue(field, []);
        }
    }

    elements.formModeBadge.textContent = "Create mode";
    elements.submitButton.textContent = `Create ${config.label.slice(0, -1) || config.label}`;
    elements.cancelButton.hidden = true;
}

function fillForm(record) {
    const config = currentConfig();
    state.editingId = record[config.idField];
    elements.recordId.value = String(state.editingId);

    for (const field of config.fields) {
        setFieldValue(field, record[field.name]);
    }

    elements.formModeBadge.textContent = `Editing ${state.editingId}`;
    elements.submitButton.textContent = "Save changes";
    elements.cancelButton.hidden = false;
    window.scrollTo({ top: 0, behavior: "smooth" });
}

function formatCellValue(value) {
    if (value === null || value === undefined || value === "") {
        return '<span class="empty-state">Empty</span>';
    }

    if (typeof value === "boolean") {
        return `<span class="table-pill">${value ? "True" : "False"}</span>`;
    }

    if (Array.isArray(value)) {
        return `<div class="value-block">${escapeHtml(JSON.stringify(value, null, 2))}</div>`;
    }

    if (typeof value === "object") {
        return `<div class="value-block">${escapeHtml(JSON.stringify(value, null, 2))}</div>`;
    }

    const stringValue = String(value);
    if (stringValue.startsWith("http://") || stringValue.startsWith("https://") || stringValue.startsWith("/")) {
        return `<a class="value-link" href="${escapeHtml(stringValue)}" target="_blank" rel="noreferrer noopener">${escapeHtml(stringValue)}</a>`;
    }

    return `<div class="value-block">${escapeHtml(stringValue)}</div>`;
}

function renderTable() {
    const config = currentConfig();
    elements.tableMeta.textContent = `${state.records.length} record${state.records.length === 1 ? "" : "s"} loaded`;
    elements.tableHeadRow.innerHTML = config.columns
        .map((column) => `<th>${escapeHtml(prettifyKey(column))}</th>`)
        .concat("<th>Actions</th>")
        .join("");

    if (!state.records.length) {
        elements.tableBody.innerHTML = `
            <tr>
                <td colspan="${config.columns.length + 1}" class="empty-state">No records yet for ${escapeHtml(config.label)}.</td>
            </tr>
        `;
        return;
    }

    elements.tableBody.innerHTML = state.records
        .map((record) => {
            const rowCells = config.columns
                .map((column) => `<td>${formatCellValue(record[column])}</td>`)
                .join("");

            return `
                <tr>
                    ${rowCells}
                    <td>
                        <div class="table-actions">
                            <button class="action-button edit" type="button" data-action="edit" data-id="${record[config.idField]}">Edit</button>
                            <button class="action-button delete" type="button" data-action="delete" data-id="${record[config.idField]}">Delete</button>
                        </div>
                    </td>
                </tr>
            `;
        })
        .join("");
}

async function request(url, options = {}) {
    const response = await fetch(url, {
        headers: {
            "Content-Type": "application/json",
        },
        ...options,
    });

    if (response.status === 204) {
        return null;
    }

    const contentType = response.headers.get("content-type") || "";
    const data = contentType.includes("application/json") ? await response.json() : null;

    if (!response.ok) {
        throw new Error(data?.detail || "Request failed");
    }

    return data;
}

function buildPayload() {
    const config = currentConfig();
    const payload = {};

    for (const field of config.fields) {
        const input = elements.form.elements.namedItem(field.name);
        if (!input) {
            continue;
        }

        if (field.type === "checkbox") {
            payload[field.name] = input.checked;
            continue;
        }

        const rawValue = input.value.trim();
        if (rawValue === "") {
            payload[field.name] = null;
            continue;
        }

        if (field.type === "number") {
            payload[field.name] = Number(rawValue);
            continue;
        }

        if (field.type === "json") {
            payload[field.name] = JSON.parse(rawValue);
            continue;
        }

        payload[field.name] = rawValue;
    }

    return payload;
}

async function loadRecords({ silent = false } = {}) {
    const config = currentConfig();
    if (!silent) {
        setStatus("Loading");
    }

    state.records = await request(config.path);
    renderTable();
    setStatus("Synced");
}

async function handleSubmit(event) {
    event.preventDefault();
    clearFeedback();
    setStatus("Saving");

    try {
        const config = currentConfig();
        const payload = buildPayload();
        const targetId = state.editingId;

        if (targetId) {
            await request(`${config.path}${targetId}`, {
                method: "PATCH",
                body: JSON.stringify(payload),
            });
            showFeedback(`${config.label} record updated successfully.`);
        } else {
            await request(config.path, {
                method: "POST",
                body: JSON.stringify(payload),
            });
            showFeedback(`${config.label} record created successfully.`);
        }

        await loadRecords({ silent: true });
        resetForm();
    } catch (error) {
        setStatus("Error");
        showFeedback(error.message, "error");
    }
}

async function handleTableClick(event) {
    const button = event.target.closest("button[data-action]");
    if (!button) {
        return;
    }

    const config = currentConfig();
    const recordId = button.dataset.id;
    const record = state.records.find((item) => String(item[config.idField]) === String(recordId));

    if (!record) {
        showFeedback("Record not found in current state.", "error");
        return;
    }

    if (button.dataset.action === "edit") {
        clearFeedback();
        fillForm(record);
        return;
    }

    if (!window.confirm(`Delete this ${config.label} record?`)) {
        return;
    }

    clearFeedback();
    setStatus("Deleting");

    try {
        await request(`${config.path}${recordId}`, { method: "DELETE" });
        showFeedback(`${config.label} record deleted successfully.`);
        await loadRecords({ silent: true });

        if (String(state.editingId) === String(recordId)) {
            resetForm();
        }
    } catch (error) {
        setStatus("Error");
        showFeedback(error.message, "error");
    }
}

async function switchEntity(entityKey) {
    if (!ENTITY_CONFIG[entityKey]) {
        return;
    }

    state.activeEntity = entityKey;
    clearFeedback();
    renderNav();
    renderEntityMeta();
    renderForm();
    renderTable();

    try {
        await loadRecords();
    } catch (error) {
        setStatus("Error");
        showFeedback(error.message, "error");
        renderTable();
    }
}

elements.nav.addEventListener("click", async (event) => {
    const button = event.target.closest("button[data-entity]");
    if (!button) {
        return;
    }

    await switchEntity(button.dataset.entity);
});

elements.form.addEventListener("submit", handleSubmit);
elements.tableBody.addEventListener("click", handleTableClick);
elements.cancelButton.addEventListener("click", () => {
    clearFeedback();
    resetForm();
});
elements.refreshButton.addEventListener("click", async () => {
    clearFeedback();
    try {
        await loadRecords();
    } catch (error) {
        setStatus("Error");
        showFeedback(error.message, "error");
    }
});

(async function init() {
    renderNav();
    renderEntityMeta();
    renderForm();

    try {
        await loadRecords();
    } catch (error) {
        setStatus("Error");
        showFeedback(error.message, "error");
        renderTable();
    }
})();
