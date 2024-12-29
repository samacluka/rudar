import { ICellRendererParams } from 'ag-grid-community';

export class CheckboxCellComponent {
    private eCheckbox: HTMLInputElement;
    private params!: ICellRendererParams;
    private onChangeHandler!: EventListener;

    init(params: ICellRendererParams): void {
        this.params = params;

        this.eCheckbox = document.createElement('input');
        this.eCheckbox.type = 'checkbox';
        this.eCheckbox.checked = params.value;

        this.onChangeHandler = this.handleCheckboxChange.bind(this);

        this.eCheckbox.addEventListener('change', this.onChangeHandler);
    }

    handleCheckboxChange(): void {
        this.params.context.handleCheckboxChange(this.params.node, this.eCheckbox);
    }

    getGui(): HTMLElement {
        return this.eCheckbox;
    }

    destroy(): void {
        this.eCheckbox.removeEventListener('change', this.onChangeHandler);
    }
}
