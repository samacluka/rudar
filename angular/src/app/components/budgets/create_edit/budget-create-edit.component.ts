import { ChangeDetectorRef, Component, OnInit, ViewChild } from '@angular/core';
import { CommonModule, Location as NgLocation } from '@angular/common';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { HttpService } from '../../../services/http.service';
import { Subscription } from 'rxjs';
import { Budget, BudgetLine, Currency, Location } from '../../../models';
import { MatFormFieldModule, MatLabel } from '@angular/material/form-field';
import { MatInput } from '@angular/material/input';
import { FormsModule } from '@angular/forms';
import { MatSlideToggleModule } from '@angular/material/slide-toggle';
import { MatButtonModule } from '@angular/material/button';
import { MatOption } from '@angular/material/select';
import { MatAutocompleteModule } from '@angular/material/autocomplete';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatIconModule } from '@angular/material/icon';
import { ToastrService } from 'ngx-toastr';
import { ToolbarComponent } from '../../partials/toolbar/toolbar.component';
import { StaticService } from '../../../services/static.service';
import { BudgetLinesTableComponent } from './budget-lines-table/budget-lines-table.component';
import { ICellRendererParams, IRowNode } from 'ag-grid-community';

@Component({
  selector: 'app-budget-create-edit',
  standalone: true,
  imports: [CommonModule, FormsModule, MatFormFieldModule, MatInput, MatAutocompleteModule, MatOption, MatLabel, MatSlideToggleModule, MatButtonModule, MatGridListModule, MatIconModule, RouterLink, ToolbarComponent, BudgetLinesTableComponent],
  templateUrl: './budget-create-edit.component.html',
  styleUrl: './budget-create-edit.component.scss'
})
export class BudgetCreateEditComponent implements OnInit {

  @ViewChild(BudgetLinesTableComponent, { static: false }) 
  budgetLinesTable: BudgetLinesTableComponent;

  public budget: Budget;
  public lines: Array<BudgetLine>;

  public lastUploadedCSV: File;

  public locations: Array<Location>;
  public locationsMap: Map<number, Location>;
  public currencies: Array<Currency>;
  public currenciesMap: Map<number, Currency>;

  private getBudgetByIdSubscription: Subscription;
  private commitBudgetSubscription: Subscription;
  private staticsHttpSubscription: Subscription;
  private locationsStaticServiceSubscription: Subscription;
  private currenciesStaticServiceSubscription: Subscription;

  constructor(private route: ActivatedRoute, private httpService: HttpService, private toastr: ToastrService, private staticService: StaticService, private ngLocation: NgLocation, private cdref: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.setBudget({} as Budget);
    this.getStatics();
  }

  ngAfterViewInit(): void {
    const id: number = new Number(this.route.snapshot.params['id']).valueOf();
    if(id){
      this.getBudgetByIdSubscription = this.httpService.getBudgetById(id).subscribe((budget: Budget) => {
        this.setBudget(budget);
      });
    }
    else {
      this.setBudget({lines: [this.budgetLinesTable.newBudgetLine()] as Array<BudgetLine>} as Budget);
    }
  }

  private getStatics(){
    if(!this.staticService.getLocations() || !this.staticService.getCurrencies()){
      this.staticsHttpSubscription = this.httpService.getStaticData().subscribe(() => {});
    }
    
    this.locationsStaticServiceSubscription = this.staticService.locations.subscribe(locations => {
      this.locations = locations;
      this.locationsMap = new Map<number, Location>();
      for(const location of locations){
        this.locationsMap.set(location.id, location);
      }
    });

    this.currenciesStaticServiceSubscription = this.staticService.currencies.subscribe(currencies => {
      this.currencies = currencies;
      this.currenciesMap = new Map<number, Currency>();
      for(const currency of currencies){
        this.currenciesMap.set(currency.id, currency);
      }
    });
  }

  private setBudget(budget: Budget){
    this.budget = budget;

    if(budget.lines?.length > 0) {
      this.lines = [...budget.lines];
    }
    
    this.cdref.detectChanges();
  }

  public hasLines(): boolean {
    return this.budgetLinesTable?.getNumLines() !== 0;
  }

  public addLine(): void {
    this.budgetLinesTable.addChildBudgetLine({
      data: {id: 0} as BudgetLine,
      node: {rowIndex: 0} as IRowNode
    } as ICellRendererParams);
  }

  public getBudgetTotal(): number {
    return this.budgetLinesTable?.getBudgetTotal() ?? 0;
  }

  public displayAutoCompleteValue(id: number): string {
    return this.locationsMap?.get(id)?.name ?? '';
  }

  public csvParser(event: Event): void {
    function countChar(char: string, search: string): number {
      const regex = new RegExp('\\' + char, 'g');
      return (search.match(regex) || []).length;
    }

    const allowedFileTypes = ["application/vnd.ms-excel", "text/csv"];
    const inputElement = event.target as HTMLInputElement;

    if (inputElement.files && inputElement.files.length > 0) {
      this.lastUploadedCSV = inputElement.files.item(0);

      const fileTypeAllowed = allowedFileTypes.includes(this.lastUploadedCSV.type);
      if(!fileTypeAllowed) return;

      const reader: FileReader = new FileReader();
      reader.readAsText(this.lastUploadedCSV);

      reader.onload = (e) => {
        const csvData: string = reader.result as string;
        
        const rowDelimiters: string = ['\n', '\;'].join('|');
        const columnDelimiter: string = ',';
        const generationDelimiter: string = '*';

        const rgx = new RegExp(rowDelimiters, 'g');
        const lines = csvData.split(rgx);

        let newBudgetLines: BudgetLine[] = [];
        let parentIds: number[] = [];
        let starCount: number;
        for (let i = 1; i < lines.length; i++) {
          const values = lines[i].split(columnDelimiter).map((item) => item.trim());

          // get parent ID based on num *'s in title
          starCount = countChar(generationDelimiter, values[0]);
          if(starCount > parentIds.length) {
            parentIds.push(newBudgetLines[newBudgetLines.length-1].id);
          }
          while(starCount < parentIds.length) parentIds.pop();

          let budgetLine = this.budgetLinesTable.newBudgetLine(parentIds[starCount-1]);
          budgetLine.title = values[0].replaceAll(generationDelimiter, '');
          budgetLine.rate = parseFloat(values[1]);
          budgetLine.quantity = parseFloat(values[2]);
          budgetLine.lineTotal = parseFloat(values[3]);

          newBudgetLines.push(budgetLine);
        }

        this.budgetLinesTable.addBudgetLines(newBudgetLines);
      };
    }
  }

  public commitBudget(){
    const isCreation: boolean = [null, undefined, 0].includes(this.budget.id);

    if([null, undefined, 0].includes(this.budget.locationId)) {
      this.toastr.error(`Missing location`, 'Error');
      return;
    }

    this.budget.lines = this.budgetLinesTable.getBudgetLines();
    this.commitBudgetSubscription = this.httpService.commitBudget(this.budget).subscribe({
      next: (budget) => {
        this.setBudget(budget);

        if(isCreation) {
          this.toastr.success(`Budget ${budget.id} created`, 'Success');
          this.ngLocation.replaceState(`/budgets/${budget.id}`);
        }
        else {
          this.toastr.success(`Budget saved`, 'Success');
        }
      },
      error: () => this.toastr.error(`Something went wrong while saving`, 'Error')
    });
  }

  ngOnDestroy(): void {
    if(this.getBudgetByIdSubscription) this.getBudgetByIdSubscription.unsubscribe();
    if(this.commitBudgetSubscription) this.commitBudgetSubscription.unsubscribe();
    if(this.staticsHttpSubscription) this.staticsHttpSubscription.unsubscribe();
    if(this.locationsStaticServiceSubscription) this.locationsStaticServiceSubscription.unsubscribe();
    if(this.currenciesStaticServiceSubscription) this.locationsStaticServiceSubscription.unsubscribe();
  }
}
