import { CommonModule } from '@angular/common';
import { Component, EventEmitter, Input, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';

@Component({
  selector: 'app-editable-list-buttons',
  standalone: true,
  imports: [CommonModule, MatButtonModule, MatIconModule, MatTooltipModule],
  templateUrl: './editable-list-buttons.component.html',
  styleUrl: './editable-list-buttons.component.scss'
})
export class EditableListButtonsComponent {

  @Input() anySelected: boolean;
  @Input() numSelected: number;
  @Input() selectedListData: any[];
  @Input() isGridDirty: boolean;

  @Input() isDeleteDisabled: boolean = false;
  @Input() isAddDisabled: boolean = false;
  @Input() isDuplicateDisabled: boolean = false;
  @Input() isSaveDisabled: boolean = false;

  @Input() isDeleteHidden: boolean = false;
  @Input() isAddHidden: boolean = false;
  @Input() isDuplicateHidden: boolean = false;
  @Input() isSaveHidden: boolean = false;

  @Output() onDelete: EventEmitter<void> = new EventEmitter<void>();
  @Output() onAdd: EventEmitter<void> = new EventEmitter<void>();
  @Output() onDuplicate: EventEmitter<any> = new EventEmitter<any>();
  @Output() onSave: EventEmitter<void> = new EventEmitter<void>();

  constructor() {}

}
