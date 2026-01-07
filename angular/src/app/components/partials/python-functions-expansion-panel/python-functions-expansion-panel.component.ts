import { Component } from '@angular/core';
import { MatExpansionModule } from '@angular/material/expansion';
import { MatListModule } from '@angular/material/list';

interface MathFunction {
  name: string,
  description: string,
  link?: string
}

@Component({
    selector: 'app-python-functions-expansion-panel',
    imports: [MatExpansionModule, MatListModule],
    templateUrl: './python-functions-expansion-panel.component.html',
    styleUrl: './python-functions-expansion-panel.component.scss'
})
export class PythonFunctionsExpansionPanelComponent {

  functions: Map<string, MathFunction[]>;
  totalFunctionCount: number;

  constructor() {
    this.functions = new Map();

    this.functions.set('Trigonometric Functions', [
      {name: "sin(x)", description: "Sine of x (in radians)"},
      {name: "cos(x)", description: "Cosine of x (in radians)"},
      {name: "tan(x)", description: "Tangent of x (in radians)"},
      {name: "asin(x)", description: "Arc sine of x (in radians)"},
      {name: "acos(x)", description: "Arc cosine of x (in radians)"},
      {name: "atan(x)", description: "Arc tangent of x (in radians)"},
      {name: "atan2(y, x)", description: "Arc tangent of y/x in radians, considering the quadrant"}
    ]);

    this.functions.set('Hyperbolic Functions', [
        {name: "sinh(x)", description: "Hyperbolic sine of x"},
        {name: "cosh(x)", description: "Hyperbolic cosine of x"},
        {name: "tanh(x)", description: "Hyperbolic tangent of x"},
        {name: "asinh(x)", description: "Inverse hyperbolic sine of x"},
        {name: "acosh(x)", description: "Inverse hyperbolic cosine of x"},
        {name: "atanh(x)", description: "Inverse hyperbolic tangent of x"}
    ]);

    this.functions.set('Exponential and Logarithmic Functions', [
        {name: "exp(x)", description: "e^x"},
        {name: "expm1(x)", description: "1 (for small values of x, this avoids precision loss)"},
        {name: "log(x[, base])", description: "Logarithm of x to the given base (default is natural log)"},
        {name: "log10(x)", description: "Logarithm base 10 of x"},
        {name: "log2(x)", description: "Logarithm base 2 of x"},
        {name: "log1p(x)", description: "Natural log of 1 + x (more precise for small values of x)"}
    ]);

    this.functions.set('Power Functions', [
        {name: "pow(x, y)", description: "x raised to the power y"},
        {name: "sqrt(x)", description: "Square root of x"},
        {name: "isqrt(x)", description: "Integer square root of x (floors the result)"},
        {name: "cbrt(x)", description: "Cube root of x (only in some Python versions, otherwise use x ** (1/3))"}
    ]);

    this.functions.set('Factorial and Combinatorics', [
        {name: "factorial(x)", description: "Factorial of x (x!)"},
        {name: "comb(n, k)", description: "Number of ways to choose k items from n without repetition (n choose k)"},
        {name: "perm(n, k)", description: "Number of ways to arrange k items from n (n perm k)"}
    ]);

    this.functions.set('Angle Conversion', [
        {name: "degrees(x)", description: "Converts radians to degrees"},
        {name: "radians(x)", description: "Converts degrees to radians"}
    ]);

    this.functions.set('Special Functions', [
        {name: "gamma(x)", description: "Gamma function of x (generalization of factorial)"},
        {name: "lgamma(x)", description: "Natural logarithm of the absolute value of the gamma function"},
        {name: "erf(x)", description: "Error function of x"},
        {name: "erfc(x)", description: "Complementary error function of x"}
    ]);

    this.functions.set('Floating Point Arithmetic', [
        {name: "ceil(x)", description: "Ceiling of x (smallest integer greater than or equal to x)"},
        {name: "floor(x)", description: "Floor of x (largest integer less than or equal to x)"},
        {name: "trunc(x)", description: "Truncates x to the integer part"},
        {name: "fmod(x, y)", description: "Remainder of x / y as per floating-point arithmetic"},
        {name: "remainder(x, y)", description: "IEEE 754-style remainder of x / y"}
    ]);

    this.functions.set('Set Functions', [
        {name: "min(x, y, ...)", description: "The smallest value from all provided values", link: "https://docs.python.org/3/library/functions.html#min"},
        {name: "max(x, y, ...)", description: "The largest value from all provided values", link: "https://docs.python.org/3/library/functions.html#max"}
    ])

    this.functions.set('Absolute Value and Sign Manipulation', [
        {name: "fabs(x)", description: "Absolute value of x"},
        {name: "copysign(x, y)", description: "Return a float with the magnitude of x but the sign of y"}
    ]);

    this.functions.set('Utility Functions', [
        {name: "hypot(x, y)", description: "Euclidean distance, sqrt(x^2 + y^2)"},
        {name: "nextafter(x, y)", description: "Return the next floating-point value after x towards y"}
    ]);

    this.functions.set('Error Handling Functions', [
        {name: "isnull(x, y)", description: "Returns y if x is not availabe. Otherwise, returns x.", link: null},
    ]);

    this.totalFunctionCount = this.getTotalFunctionCount();
  }

  getLink(func: MathFunction){
    if(func.link) return func.link;
    const id: string = func.name.replace(/\(.*\)/, '');
    return `https://docs.python.org/3/library/math.html#math.${id}`;
  }

  getTotalFunctionCount(): number {
    let sum: number = 0;
    for(let functions of this.functions.values()){
      sum += functions.length;
    }
    return sum;
  }  

}
