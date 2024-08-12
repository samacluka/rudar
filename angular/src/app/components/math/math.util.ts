import { ValueSetterParams } from 'ag-grid-community';

export function variableNameValueSetter(params: ValueSetterParams) {
    let newValue = params.newValue;
    if(!isValidVariableName(newValue)) {
      this.toastr.error('Variable names must only contain letters, numbers, and underscores');
      newValue = removeAndCamelCase(newValue);
      params.data.variableName = newValue;
    }
    return newValue !== params.oldValue;
  }

function isValidVariableName(str: string) {
    const regex = /^[a-zA-Z0-9_]+$/;
    return regex.test(str);
}

function removeAndCamelCase(str) {
    return str
        .replace(/[^a-zA-Z0-9\s]/g, '')
        .trim()
        .split(/\s+/)
        .map((word, index) => {
            if (index === 0) {
                return word.toLowerCase();
            }
            return word.charAt(0).toUpperCase() + word.slice(1).toLowerCase();
        })
        .join('');
}
