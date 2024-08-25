import { CommonModule } from '@angular/common';
import { Component, EventEmitter, Input, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';

@Component({
    selector: 'app-base-buttons',
    standalone: true,
    imports: [CommonModule, MatButtonModule, MatIconModule],
    templateUrl: './base-buttons.component.html',
})
export abstract class BaseButtonsComponent {

    @Input() anySelected: boolean;
    @Input() isGridDirty: boolean;

    @Output() onDelete: EventEmitter<void> = new EventEmitter<void>();
    @Output() onAdd: EventEmitter<void> = new EventEmitter<void>();
    @Output() onSave: EventEmitter<void> = new EventEmitter<void>();

    constructor() {}

}