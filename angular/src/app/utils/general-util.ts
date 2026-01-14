export class GeneralUtil {
    static debounce<T extends (...args: any[]) => void>(func: T, wait: number): (...args: Parameters<T>) => void {
        let timeout: ReturnType<typeof setTimeout> | null = null;
        return (...args: Parameters<T>) => {
          if (timeout) {
            clearTimeout(timeout);
          }
          timeout = setTimeout(() => func(...args), wait);
        };
    }

    static roundToPrecision(value: number, precision: number = 2, base: number = 10): string {
      const numerator: number = value * Math.pow(base, precision);
      const denominator: number = Math.pow(base, precision);
      value = Math.round(numerator) / denominator;
      value = Number.isNaN(value) ? null : value;
      return value?.toLocaleString(navigator.language, { minimumFractionDigits: precision, maximumFractionDigits: precision });
    }
}