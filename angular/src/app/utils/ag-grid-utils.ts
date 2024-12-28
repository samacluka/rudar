import { INumberFilterParams, IFilterOptionDef } from 'ag-grid-community';

export const BooleanFilter: INumberFilterParams = {
    filterOptions: [
        {
          displayKey: 'none',
          displayName: '<None>',
          predicate: (_, cellValue) => true,
          numberOfInputs: 0,
        },
        {
          displayKey: 'blank',
          displayName: 'Blank',
          predicate: (_, cellValue) => cellValue === null || cellValue === undefined,
          numberOfInputs: 0,
        },
        {
          displayKey: 'notBlank',
          displayName: 'Not Blank',
          predicate: (_, cellValue) => cellValue !== null && cellValue !== undefined,
          numberOfInputs: 0,
        },
        {
            displayKey: 'true',
            displayName: 'True',
            predicate: (_, cellValue) => +cellValue === 1,
            numberOfInputs: 0,
        },
        {
            displayKey: 'false',
            displayName: 'False',
            predicate: (_, cellValue) => +cellValue === 0,
            numberOfInputs: 0,
        }
    ] as IFilterOptionDef[]
  }