import { Component } from '@angular/core';
import { MatExpansionModule } from '@angular/material/expansion';
import { MatListModule } from '@angular/material/list';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from "@angular/material/tooltip";
import { MatButtonModule } from '@angular/material/button';
import { MatDividerModule } from '@angular/material/divider';

interface MathFunction {
  name: string,
  description: string,
  link?: string
}

@Component({
    selector: 'app-python-functions-expansion-panel',
    imports: [MatExpansionModule, MatListModule, MatButtonModule, MatIconModule, MatTooltipModule, MatDividerModule],
    templateUrl: './python-functions-expansion-panel.component.html',
    styleUrl: './python-functions-expansion-panel.component.scss'
})
export class PythonFunctionsExpansionPanelComponent {

  functions: Map<string, MathFunction[]>;
  totalFunctionCount: number;

  constructor() {
    this.functions = new Map();

    this.functions.set('Trigonometric Functions', [
      {name: "sin(x)", description: "Sine of x (in radians)", link: "https://docs.python.org/3/library/math.html#math.sin"},
      {name: "cos(x)", description: "Cosine of x (in radians)", link: "https://docs.python.org/3/library/math.html#math.cos"},
      {name: "tan(x)", description: "Tangent of x (in radians)", link: "https://docs.python.org/3/library/math.html#math.tan"},
      {name: "asin(x)", description: "Arc sine of x (in radians)", link: "https://docs.python.org/3/library/math.html#math.asin"},
      {name: "acos(x)", description: "Arc cosine of x (in radians)", link: "https://docs.python.org/3/library/math.html#math.acos"},
      {name: "atan(x)", description: "Arc tangent of x (in radians)", link: "https://docs.python.org/3/library/math.html#math.atan"},
      {name: "atan2(y, x)", description: "Arc tangent of y/x in radians, considering the quadrant", link: "https://docs.python.org/3/library/math.html#math.atan2"}
    ]);

    this.functions.set('Hyperbolic Functions', [
        {name: "sinh(x)", description: "Hyperbolic sine of x", link: "https://docs.python.org/3/library/math.html#math.sinh"},
        {name: "cosh(x)", description: "Hyperbolic cosine of x", link: "https://docs.python.org/3/library/math.html#math.cosh"},
        {name: "tanh(x)", description: "Hyperbolic tangent of x", link: "https://docs.python.org/3/library/math.html#math.tanh"},
        {name: "asinh(x)", description: "Inverse hyperbolic sine of x", link: "https://docs.python.org/3/library/math.html#math.asinh"},
        {name: "acosh(x)", description: "Inverse hyperbolic cosine of x", link: "https://docs.python.org/3/library/math.html#math.acosh"},
        {name: "atanh(x)", description: "Inverse hyperbolic tangent of x", link: "https://docs.python.org/3/library/math.html#math.atanh"}
    ]);

    this.functions.set('Exponential and Logarithmic Functions', [
        {name: "exp(x)", description: "e^x", link: "https://docs.python.org/3/library/math.html#math.exp"},
        {name: "expm1(x)", description: "1 (for small values of x, this avoids precision loss)", link: "https://docs.python.org/3/library/math.html#math.expm1"},
        {name: "log(x[, base])", description: "Logarithm of x to the given base (default is natural log)", link: "https://docs.python.org/3/library/math.html#math.log"},
        {name: "log10(x)", description: "Logarithm base 10 of x", link: "https://docs.python.org/3/library/math.html#math.log10"},
        {name: "log2(x)", description: "Logarithm base 2 of x", link: "https://docs.python.org/3/library/math.html#math.log2"},
        {name: "log1p(x)", description: "Natural log of 1 + x (more precise for small values of x)", link: "https://docs.python.org/3/library/math.html#math.log1p"}
    ]);

    this.functions.set('Power Functions', [
        {name: "pow(x, y)", description: "x raised to the power y", link: "https://docs.python.org/3/library/math.html#math.pow"},
        {name: "sqrt(x)", description: "Square root of x", link: "https://docs.python.org/3/library/math.html#math.sqrt"},
        {name: "isqrt(x)", description: "Integer square root of x (floors the result)", link: "https://docs.python.org/3/library/math.html#math.isqrt"},
        {name: "cbrt(x)", description: "Cube root of x (only in some Python versions, otherwise use x ** (1/3))", link: "https://docs.python.org/3/library/math.html#math.cbrt"}
    ]);

    this.functions.set('Factorial and Combinatorics', [
        {name: "factorial(x)", description: "Factorial of x (x!)", link: "https://docs.python.org/3/library/math.html#math.factorial"},
        {name: "comb(n, k)", description: "Number of ways to choose k items from n without repetition (n choose k)", link: "https://docs.python.org/3/library/math.html#math.comb"},
        {name: "perm(n, k)", description: "Number of ways to arrange k items from n (n perm k)", link: "https://docs.python.org/3/library/math.html#math.perm"}
    ]);

    this.functions.set('Angle Conversion', [
        {name: "degrees(x)", description: "Converts radians to degrees", link: "https://docs.python.org/3/library/math.html#math.degrees"},
        {name: "radians(x)", description: "Converts degrees to radians", link: "https://docs.python.org/3/library/math.html#math.radians"}
    ]);

    this.functions.set('Special Functions', [
        {name: "gamma(x)", description: "Gamma function of x (generalization of factorial)", link: "https://docs.python.org/3/library/math.html#math.gamma"},
        {name: "lgamma(x)", description: "Natural logarithm of the absolute value of the gamma function", link: "https://docs.python.org/3/library/math.html#math.lgamma"},
        {name: "erf(x)", description: "Error function of x", link: "https://docs.python.org/3/library/math.html#math.erf"},
        {name: "erfc(x)", description: "Complementary error function of x", link: "https://docs.python.org/3/library/math.html#math.erfc"}
    ]);

    this.functions.set('Floating Point Arithmetic', [
        {name: "ceil(x)", description: "Ceiling of x (smallest integer greater than or equal to x)", link: "https://docs.python.org/3/library/math.html#math.ceil"},
        {name: "floor(x)", description: "Floor of x (largest integer less than or equal to x)", link: "https://docs.python.org/3/library/math.html#math.floor"},
        {name: "trunc(x)", description: "Truncates x to the integer part", link: "https://docs.python.org/3/library/math.html#math.trunc"},
        {name: "fmod(x, y)", description: "Remainder of x / y as per floating-point arithmetic", link: "https://docs.python.org/3/library/math.html#math.fmod"},
        {name: "remainder(x, y)", description: "IEEE 754-style remainder of x / y", link: "https://docs.python.org/3/library/math.html#math.remainder"},
        {name: "round(x, y)", description: "Round x to y decimal places", link: null}
    ]);

    this.functions.set('Absolute Value and Sign Manipulation', [
        {name: "abs(x)", description: "Absolute value of x", link: "https://docs.python.org/3/library/functions.html#abs"},
        {name: "fabs(x)", description: "Absolute value of x with floating point conversion attempt.", link: "https://docs.python.org/3/library/math.html#math.fabs"},
        {name: "copysign(x, y)", description: "Return a float with the magnitude of x but the sign of y", link: "https://docs.python.org/3/library/math.html#math.copysign"}
    ]);

    this.functions.set('Utility Functions', [
        {name: "hypot(x, y)", description: "Euclidean distance, sqrt(x^2 + y^2)", link: "https://docs.python.org/3/library/math.html#math.hypot"},
        {name: "nextafter(x, y)", description: "Return the next floating-point value after x towards y", link: "https://docs.python.org/3/library/math.html#math.nextafter"}
    ]);

    this.functions.set('Error Handling', [
        {name: "isnull(x, y)", description: "Returns y if x is not availabe. Otherwise, returns x.", link: null},
    ]);

    this.functions.set('Dates', [
        {name: "date_diff(x, y[, units='days'|'months'|'years'|'weeks'])", description: "The difference between x and y in the specified units. Default unit is 'days'.", link: null},
        {name: "date_add(x, y[, units='days'|'months'|'years'|'weeks'])", description: "Add y (of the specified units, default='days') to x.", link: null},
        {name: "parse_date(x)", description: "Interpret date string as date object.", link: null},
        {name: "today()", description: "Return the current local date and time.", link: "https://docs.python.org/3/library/datetime.html#datetime.datetime.today"},
    ]);

    this.functions.set('Strings', [
        {name: "str_len(x)", description: "The length of x.", link: null},
        {name: "substr(x, y[, z])", description: "Provides the sub section of x from y to z. Omitting z yeilds from y to end.", link: null},
        {name: "concat(x, y, ...)", description: "Joins all provided strings into one.", link: null},
        {name: "upper(x)", description: "The upper-case version of the x.", link: "https://docs.python.org/3/library/string.html#string.ascii_uppercase"},
        {name: "lower(x)", description: "The lower-case version of the x.", link: "https://docs.python.org/3/library/string.html#string.ascii_lowercase"},
        {name: "trim(x)", description: "Removes spaces from both ends of x.", link: null},
    ]);

    this.functions.set('Logic and Control Flow', [
        {name: "if(x, y, z)", description: "If x is truthy yeild y else z.", link: null},
        {name: "switch(x, y, z, ...)", description: "Switch/case like functionality. E.g. switch($product, 'gold', 4600, 'silver', 90, -1) yeilds the price of the product and -1 if neither.", link: null},
        {name: "coalesce(x, y, ...)", description: "Yeilds the first non-null value.", link: null},
        {name: "in(x, ...)", description: "Is x in rest of given arguments.", link: null},
        {name: "between(x, y, z)", description: "Is y <= x <= z", link: null}
    ]);

    this.functions.set('Arrays', [
        {name: "list_sum(x)", description: "The sum of all values in x.", link: null},
        {name: "list_avg(x)", description: "The average of all values in x.", link: null},
        {name: "list_contains(x, y)", description: "Is value x in list y.", link: null},
        {name: "len(x)", description: "The length of x.", link: null},
        {name: "min(x, y, ...)", description: "The smallest value from all provided values", link: "https://docs.python.org/3/library/functions.html#min"},
        {name: "max(x, y, ...)", description: "The largest value from all provided values", link: "https://docs.python.org/3/library/functions.html#max"}
    ]);

    this.functions.set('Regular Expressions', [
        {name: "regex_match(x, y)", description: "Does the pattern x exist in the string y.", link: null},
        {name: "regex_extract(x, y[, z])", description: "Yeild the group z (default 0) from the matches of pattern x on string y.", link: null}
    ]);

    this.functions.set('Type Conversions', [
        {name: "int(x)", description: "Convert x to integer.", link: null},
        {name: "float(x)", description: "Convert x to floating point number.", link: null},
        {name: "str(x)", description: "Convert x to string.", link: null},
        {name: "bool(x)", description: "Convert x to boolean.", link: null}
    ]);

    this.totalFunctionCount = this.getTotalFunctionCount();
  }

  getTotalFunctionCount(): number {
    let sum: number = 0;
    for(let functions of this.functions.values()){
      sum += functions.length;
    }
    return sum;
  }

  openLink(link: string): void {
    window.open(link, '_blank');
  }
}
