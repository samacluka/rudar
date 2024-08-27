package com.mine.planning.utils;

import java.lang.reflect.Method;
import java.math.BigDecimal;
import java.util.*;
import java.util.function.Function;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import com.mine.planning.models.entities.Evaluation;
import com.mine.planning.models.entities.Expression;
import com.mine.planning.models.grouped.MathFunction;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class ExpressionsUtil {
    private static Map<String, Function<double[], Double>> functions;
    private static final Logger LOG = LoggerFactory.getLogger(ExpressionsUtil.class);

    public static List<MathFunction> getMathFunctions(){
        return Arrays.stream(Math.class.getDeclaredMethods())
                .filter(method -> method.getReturnType().equals(double.class)
                        && Arrays.stream(method.getParameterTypes()).allMatch(arg -> arg.equals(double.class)))
                .sorted(Comparator.comparing(Method::getName))
                .map(method -> {
                    Class<?>[] parameterTypes = method.getParameterTypes();
                    return new MathFunction(method.getName(), parameterTypes.length);
                }).toList();
    }

    // Public method to evaluate expressions
    public static List<Evaluation> evaluateExpressions(Map<String, Double> variables, Map<String, Expression> expressions) {
        if(expressions == null || expressions.isEmpty()) return Collections.emptyList();

        initializeFunctions();

        List<Evaluation> evaluated = new LinkedList<>();

        for (Map.Entry<String, Expression> entry : expressions.entrySet()) {
            String key = entry.getKey();
            Expression expression = entry.getValue();

            Double result = null;
            Evaluation evaluation = new Evaluation();
            try {
                result = evaluate(variables, expression.getExpression());
            } catch(EmptyStackException e) {
                evaluation.setNotes("Unknown token in expression");
            } catch(Exception e) {
                evaluation.setNotes(e.getMessage());
            }

            variables.put(key, result);

            evaluation.setExpressionId(expression.getId());
            evaluation.setVariableName(expression.getVariableName());
            evaluation.setDisplayName(expression.getDisplayName());
            evaluation.setExpressionString(expression.getExpression());
            evaluation.setUomId(expression.getUomId());
            evaluation.setValue(result);
            evaluation.setOrderNumber(expression.getOrderNumber());
            evaluated.add(evaluation);
        }

        return evaluated;
    }

    // Initialize the function map with Math functions using reflection
    private static void initializeFunctions() {
        functions = new HashMap<>();

        Method[] methods = Math.class.getDeclaredMethods();

        Arrays.stream(methods)
                .filter(method -> method.getReturnType().equals(double.class)
                        && Arrays.stream(method.getParameterTypes()).allMatch(arg -> arg.equals(double.class)))
                .forEach(method -> {
                    functions.put(method.getName(), args -> {
                        try {
                            Class<?>[] parameterTypes = method.getParameterTypes();
                            if (parameterTypes.length == args.length) {
                                Object[] convertedArgs = Arrays.stream(args).boxed().toArray();
                                return (Double) method.invoke(null, convertedArgs);
                            }
                            else {
                                throw new IllegalArgumentException("Argument length mismatch for method: " + method.getName());
                            }
                        } catch (Exception e) {
                            LOG.error(e.getMessage());
                            throw new RuntimeException(e);
                        }
                    });
                });
    }

    private static String doubleToString(Double number){
        if(number == null || number.isNaN()) return "";
        BigDecimal bd = new BigDecimal(number);
        return bd.toPlainString();
    }

    // Method to evaluate an expression
    private static double evaluate(Map<String, Double> variables, String expression) {
        // Replace variables in the expression with their values
        List<String> found = getVariables(expression);
        for (String key : found) {
            Double value = variables.get(key);
            if(value == null) throw new IllegalStateException(String.format("Variable %s not found or invalid", key));
            expression = expression.replace("$" + key, doubleToString(value));
        }

        return evaluateExpression(expression);
    }

    public static List<String> getVariables(String expression) {
        Pattern pattern = Pattern.compile(StringUtil.EXPRESSION_VARIABLE_STRUCTURE_REGEX);
        Matcher matcher = pattern.matcher(expression);

        List<String> matches = new ArrayList<>();
        while (matcher.find()) {
            matches.add(matcher.group(1));
        }

        return matches;
    }

    // Method to evaluate a mathematical expression string using BEDMAS rules and Math methods
    private static double evaluateExpression(String expression) {
        // Handle functions like sin, cos, etc.
        expression = handleFunctions(expression);

        // Remove spaces
        expression = expression.replaceAll("\\s", "");

        Stack<Double> values = new Stack<>();
        Stack<Character> ops = new Stack<>();

        for (int i = 0; i < expression.length(); i++) {
            char c = expression.charAt(i);

            // Handle negative numbers
            if (c == '-' && (i == 0 || expression.charAt(i - 1) == '(' || isOperator(expression.charAt(i - 1)))) {
                StringBuilder sb = new StringBuilder();
                sb.append(c);
                i++;
                while (i < expression.length() && (Character.isDigit(expression.charAt(i)) || expression.charAt(i) == '.')) {
                    sb.append(expression.charAt(i++));
                }
                values.push(Double.parseDouble(sb.toString()));
                i--; // Adjust because of i++ in loop
            }
            // If current character is a digit or '.', add to the number
            else if (Character.isDigit(c) || c == '.') {
                StringBuilder sb = new StringBuilder();
                while (i < expression.length() && (Character.isDigit(expression.charAt(i)) || expression.charAt(i) == '.')) {
                    sb.append(expression.charAt(i++));
                }
                values.push(Double.parseDouble(sb.toString()));
                i--; // Adjust because of i++ in loop
            }
            // If current character is an opening bracket, push to ops
            else if (c == '(') {
                ops.push(c);
            }
            // If current character is a closing bracket, solve the bracket
            else if (c == ')') {
                while (ops.peek() != '(') {
                    values.push(applyOp(ops.pop(), values.pop(), values.pop()));
                }
                ops.pop();
            }
            // If current character is an operator
            else if (isOperator(c)) {
                while (!ops.isEmpty() && hasPrecedence(c, ops.peek())) {
                    values.push(applyOp(ops.pop(), values.pop(), values.pop()));
                }
                ops.push(c);
            }
        }

        // Apply remaining ops to remaining values
        while (!ops.isEmpty()) {
            values.push(applyOp(ops.pop(), values.pop(), values.pop()));
        }

        return values.pop();
    }

    // Method to handle functions with multiple arguments
    private static String handleFunctions(String expression) {
        for (String func : functions.keySet()) {
            int index = expression.indexOf(func + "(");
            while (index != -1) {
                int start = index + func.length() + 1;
                int end = findClosingBracket(expression, start);
                String arguments = expression.substring(start, end);

                // initialize to empty array + check if any arguments
                // to cover the case of a function that takes no arguments
                double[] args = new double[0];
                if(!arguments.isBlank()){
                    // Split arguments by comma and evaluate each
                    String[] argStrings = arguments.split(",");
                    args = new double[argStrings.length];
                    for (int i = 0; i < argStrings.length; i++) {
                        args[i] = evaluateExpression(argStrings[i].trim());
                    }
                }

                // Apply the function
                double result = functions.get(func).apply(args);

                // Replace the function call in the expression with its result
                expression = expression.substring(0, index) + result + expression.substring(end + 1);

                index = expression.indexOf(func + "(", index + 1);
            }
        }

        return expression;
    }

    // Method to find the corresponding closing bracket for a function
    private static int findClosingBracket(String expression, int startIndex) {
        Stack<Character> stack = new Stack<>();
        for (int i = startIndex; i < expression.length(); i++) {
            if (expression.charAt(i) == '(') {
                stack.push('(');
            } else if (expression.charAt(i) == ')') {
                if (stack.isEmpty()) {
                    return i;
                }
                stack.pop();
            }
        }
        return -1; // This should not happen if the expression is well-formed
    }

    // Method to determine precedence of operators
    private static boolean hasPrecedence(char op1, char op2) {
        if (op2 == '(' || op2 == ')') return false;
        if ((op1 == '*' || op1 == '/' || op1 == '%') && (op2 == '+' || op2 == '-')) return false;
        if (op1 == '^' && (op2 != '^')) return false;
        return true;
    }

    // Method to apply an operation to two operands
    private static double applyOp(char op, double b, double a) {
        return switch (op) {
            case '+' -> a + b;
            case '-' -> a - b;
            case '*' -> a * b;
            case '/' -> {
                if (b == 0) throw new UnsupportedOperationException("Cannot divide by zero");
                yield a / b;
            }
            case '%' -> {
                if (b == 0) throw new UnsupportedOperationException("Cannot divide by zero");
                yield a % b;
            }
            case '^' -> Math.pow(a, b);
            default -> 0;
        };
    }

    // Helper method to determine if a character is an operator
    private static boolean isOperator(char c) {
        return c == '+' || c == '-' || c == '*' || c == '/' || c == '%' || c == '^';
    }
}
