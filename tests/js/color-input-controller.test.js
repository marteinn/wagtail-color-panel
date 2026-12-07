import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { JSDOM } from "jsdom";
import { afterEach, describe, expect, test, vi } from "vitest";

const root = fileURLToPath(new URL("../../", import.meta.url));

const paths = {
    stimulus: "node_modules/@hotwired/stimulus/dist/stimulus.umd.js",
    controller: "wagtail_color_panel/static/wagtail_color_panel/js/color-input-controller.js",
};

function widgetHtml(value) {
    const valueAttr = value === null ? "" : `value="${value}" `;
    return `
        <div class="color-input-widget" data-controller="color-input">
            <input type="text" name="color" ${valueAttr}class="color-input-widget__text-input" id="id_color" data-color-input-target="text" data-action="input-&gt;color-input#updatePicker">
            <input class="color-input-widget__color-input" type="color" ${valueAttr}id="id_color-color" data-color-input-target="picker" data-action="input->color-input#updateText">
        </div>
    `;
}

function loadScript(window, path) {
    const script = window.document.createElement("script");
    script.textContent = readFileSync(root + path, "utf8");
    window.document.head.appendChild(script);
}

function nextTick() {
    return new Promise((resolve) => setTimeout(resolve, 0));
}

async function createEnv(html = "") {
    const dom = new JSDOM(`<!doctype html><html><head></head><body>${html}</body></html>`, {
        runScripts: "dangerously",
        url: "http://localhost/admin/pages/1/edit/",
    });
    const { window } = dom;

    loadScript(window, paths.stimulus);
    const app = new window.Stimulus.Application(window.document.documentElement);
    await app.start();
    window.StimulusModule = window.Stimulus;
    window.wagtail = { app };
    loadScript(window, paths.controller);
    await nextTick();

    return {
        window,
        text: () => window.document.getElementById("id_color"),
        picker: () => window.document.getElementById("id_color-color"),
        cleanup() {
            app.stop();
            window.close();
        },
    };
}

function type(env, input, value) {
    input.value = value;
    input.dispatchEvent(new env.window.Event("input", { bubbles: true }));
}

describe("ColorInputController", () => {
    let env;

    afterEach(() => env.cleanup());

    test("typing a valid hex updates the picker", async () => {
        env = await createEnv(widgetHtml("#12AB34"));

        type(env, env.text(), "#AABBCC");

        expect(env.picker().value).toBe("#aabbcc");
    });

    test("typing a partial hex leaves the picker unchanged", async () => {
        env = await createEnv(widgetHtml("#12AB34"));

        type(env, env.text(), "#AB");

        expect(env.picker().value).toBe("#12ab34");
    });

    test("picking a color updates the text and dispatches change", async () => {
        env = await createEnv(widgetHtml("#12AB34"));
        const onChange = vi.fn();
        env.window.document.body.addEventListener("change", onChange);

        type(env, env.picker(), "#ff0000");

        expect(env.text().value).toBe("#ff0000");
        expect(onChange).toHaveBeenCalledOnce();
        expect(onChange.mock.calls[0][0].target).toBe(env.text());
    });

    test("syncs the picker from a value set right after insertion", async () => {
        env = await createEnv();
        const placeholder = env.window.document.createElement("div");
        env.window.document.body.appendChild(placeholder);

        placeholder.outerHTML = widgetHtml(null);
        env.text().value = "#12AB34";
        await nextTick();

        expect(env.picker().value).toBe("#12ab34");
    });
});
