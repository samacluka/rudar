import { CellClassParams, ValueSetterParams, IRowNode } from 'ag-grid-community';

export interface MathFunction {
    name: string,
    description: string
}

export function areVarsAvailable(expression: string, availableVars: string[]): boolean {
    if(expression?.trim().length === 0) return true;
    const usedVars: string[] = getVariables(expression);
    return isSubset(availableVars, usedVars);
}

function getVariables(expression: string): string[] {
    const regex = /\$([a-zA-Z0-9_]+)/g;
    let match: RegExpExecArray | null;
    const results: string[] = [];

    while ((match = regex.exec(expression)) !== null) {
        results.push(match[1]);
    }

    return results;
}

function isSubset<T>(larger: T[], smaller: T[]): boolean {
    if(larger === undefined || larger === null || smaller === undefined || smaller === null) return false;
    return smaller.every(e => larger.includes(e));
}

export function variableNameValueSetter(params: ValueSetterParams, that: any): boolean {
    let newValue = params.newValue;
    if(!isValidVariableName(newValue)) {
      that.toastr.error('Variable names must only contain letters, numbers, and underscores');
      newValue = removeAndCamelCase(newValue);
    }
    params.data.variableName = newValue;
    that.syncListData();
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

export function variableNameCellStyles(params: CellClassParams, duplicates: string[]): {[key: string]: string} {
    if (duplicates.includes(params.data.variableName)) {
        return {'border-color': 'red'};
    }
    return {'border-color': ''};
}

export function duplicityCheck(duplicates: string[], that: any){
    let variableNames: string[] = [];
    that.duplicates = duplicates;
    that.gridApi?.forEachNode((rowNode: IRowNode) => variableNames.push(rowNode.data.variableName));
    that.hasDuplicates = hasDuplicates(duplicates, variableNames);
    that.cdr.detectChanges();
    setTimeout(() => that.gridApi?.refreshCells({ force: true, columns: ['variableName'] }), 0);
}

function hasDuplicates(duplicates: string[], variableNames: string[]): boolean {
    if(!duplicates?.length || !variableNames?.length) return false;
    return duplicates.some(e => variableNames.includes(e));
}

export const functions: Map<string, MathFunction[]> = new Map();
functions.set('Trigonometric Functions', [
  {name: "sin(x)", description: "Sine of x (in radians)"},
  {name: "cos(x)", description: "Cosine of x (in radians)"},
  {name: "tan(x)", description: "Tangent of x (in radians)"},
  {name: "asin(x)", description: "Arc sine of x (in radians)"},
  {name: "acos(x)", description: "Arc cosine of x (in radians)"},
  {name: "atan(x)", description: "Arc tangent of x (in radians)"},
  {name: "atan2(y, x)", description: "Arc tangent of y/x in radians, considering the quadrant"}
]);

functions.set('Hyperbolic Functions', [
    {name: "sinh(x)", description: "Hyperbolic sine of x"},
    {name: "cosh(x)", description: "Hyperbolic cosine of x"},
    {name: "tanh(x)", description: "Hyperbolic tangent of x"},
    {name: "asinh(x)", description: "Inverse hyperbolic sine of x"},
    {name: "acosh(x)", description: "Inverse hyperbolic cosine of x"},
    {name: "atanh(x)", description: "Inverse hyperbolic tangent of x"}
]);

functions.set('Exponential and Logarithmic Functions', [
    {name: "exp(x)", description: "e^x"},
    {name: "expm1(x)", description: "1 (for small values of x, this avoids precision loss)"},
    {name: "log(x[, base])", description: "Logarithm of x to the given base (default is natural log)"},
    {name: "log10(x)", description: "Logarithm base 10 of x"},
    {name: "log2(x)", description: "Logarithm base 2 of x"},
    {name: "log1p(x)", description: "Natural log of 1 + x (more precise for small values of x)"}
]);

functions.set('Power Functions', [
    {name: "pow(x, y)", description: "x raised to the power y"},
    {name: "sqrt(x)", description: "Square root of x"},
    {name: "isqrt(x)", description: "Integer square root of x (floors the result)"},
    {name: "cbrt(x)", description: "Cube root of x (only in some Python versions, otherwise use x ** (1/3))"}
]);

functions.set('Factorial and Combinatorics', [
    {name: "factorial(x)", description: "Factorial of x (x!)"},
    {name: "comb(n, k)", description: "Number of ways to choose k items from n without repetition (n choose k)"},
    {name: "perm(n, k)", description: "Number of ways to arrange k items from n (n perm k)"}
]);

functions.set('Angle Conversion', [
    {name: "degrees(x)", description: "Converts radians to degrees"},
    {name: "radians(x)", description: "Converts degrees to radians"}
]);

functions.set('Special Functions', [
    {name: "gamma(x)", description: "Gamma function of x (generalization of factorial)"},
    {name: "lgamma(x)", description: "Natural logarithm of the absolute value of the gamma function"},
    {name: "erf(x)", description: "Error function of x"},
    {name: "erfc(x)", description: "Complementary error function of x"}
]);

functions.set('Special Functions', [
    {name: "ceil(x)", description: "Ceiling of x (smallest integer greater than or equal to x)"},
    {name: "floor(x)", description: "Floor of x (largest integer less than or equal to x)"},
    {name: "trunc(x)", description: "Truncates x to the integer part"},
    {name: "fmod(x, y)", description: "Remainder of x / y as per floating-point arithmetic"},
    {name: "remainder(x, y)", description: "IEEE 754-style remainder of x / y"},
    {name: "copysign(x, y)", description: "Returns x with the sign of y"},
    {name: "modf(x)", description: "Returns the fractional and integer parts of x as a tuple"}
]);

functions.set('Absolute Value and Sign Manipulation', [
    {name: "fabs(x)", description: "Absolute value of x"},
    {name: "copysign(x, y)", description: "Return a float with the magnitude of x but the sign of y"}
]);

functions.set('Utility Functions', [
    {name: "hypot(x, y)", description: "Euclidean distance, sqrt(x^2 + y^2)"},
    {name: "isfinite(x)", description: "Returns True if x is neither infinity nor NaN"},
    {name: "isnan(x)", description: "Returns True if x is NaN (not a number)"},
    {name: "isinf(x)", description: "Returns True if x is positive or negative infinity"},
    {name: "nextafter(x, y)", description: "Return the next floating-point value after x towards y"}
]);