window.wagtail.app.register(
    'color-input',
    class extends window.StimulusModule.Controller {
        static targets = ['text', 'picker'];

        connect() {
            this.updatePicker();
        }

        updatePicker() {
            if (/^#[0-9a-fA-F]{6}$/.test(this.textTarget.value)) {
                this.pickerTarget.value = this.textTarget.value;
            }
        }

        updateText() {
            this.textTarget.value = this.pickerTarget.value;
            this.textTarget.dispatchEvent(new Event('change', { bubbles: true }));
        }
    },
);
