package com.mine.planning.utils;

import lombok.AccessLevel;
import lombok.NoArgsConstructor;

@NoArgsConstructor(access = AccessLevel.PRIVATE)
public class VariableNameUtil {

    private final static String ALLOWED_CHARACTERS = "a-zA-Z0-9_";

    // valid regex for all allowed characters
    public final static String ALLOWED_CHARACTERS_REGEX = "[" + ALLOWED_CHARACTERS + "]";

    // negates (using ^) the allowed characters
    public final static String NOT_ALLOWED_CHARACTERS_REGEX = "[^" + ALLOWED_CHARACTERS + "]";

    // Starts with "$" + groups the allowed characters (i.e. uses regex group notation "()" )
    public final static String EXPRESSION_VARIABLE_STRUCTURE_REGEX = "\\$(" + ALLOWED_CHARACTERS_REGEX + "+)";

    public static String removeNonAlphaNumeric(String input) {
        if (input == null) {
            return null;
        }
        // Use regular expression to keep only alphanumeric characters and underscores
        return input.replaceAll(NOT_ALLOWED_CHARACTERS_REGEX, "");
    }
}
