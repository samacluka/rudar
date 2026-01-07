package com.rudar.missioncontrol.utils;

import lombok.AccessLevel;
import lombok.NoArgsConstructor;

@NoArgsConstructor(access = AccessLevel.PRIVATE)
public class StringUtil {

    private final static String ALLOWED_CHARACTERS = "a-zA-Z0-9_";

    // valid regex for all allowed characters
    public final static String ALLOWED_CHARACTERS_REGEX = "[" + ALLOWED_CHARACTERS + "]";

    // negates (using ^) the allowed characters
    public final static String NOT_ALLOWED_CHARACTERS_REGEX = "[^" + ALLOWED_CHARACTERS + "]";

    // Starts with "$" + groups the allowed characters (i.e. uses regex group notation "()" )
    public final static String EXPRESSION_VARIABLE_STRUCTURE_REGEX = "\\$(" + ALLOWED_CHARACTERS_REGEX + "+)";

    public static String removeWhiteSpace(String str){
        return str.replaceAll("\\s+", "");
    }

    public static String prepareVariableName(String str) {
        // Remove all non-alphanumeric characters (excluding whitespace)
        String cleanedStr = str.replaceAll("[^a-zA-Z0-9\\s]", "").trim();

        // Split the cleaned string into words using whitespace as the delimiter
        String[] words = cleanedStr.split("\\s+");

        // StringBuilder to construct the camelCase result
        StringBuilder camelCaseStr = new StringBuilder();

        for (int i = 0; i < words.length; i++) {
            String word = words[i];
            if (i == 0) {
                camelCaseStr.append(word.substring(0, 1).toLowerCase());
                camelCaseStr.append(word.substring(1));
            } else {
                camelCaseStr.append(word.substring(0, 1).toUpperCase());
                camelCaseStr.append(word.substring(1).toLowerCase());
            }
        }

        // remove leading digits - python expects only leading letters or underscores
        return camelCaseStr.toString().replaceFirst("^[0-9]+", "");
    }

    public static String leftPad(Long num){
        return leftPad(num, '0', 5);
    }

    public static String leftPad(Long num, char pad, int length){
        if(num == null) return null;
        String numStr = String.valueOf(num);
        return String.valueOf(pad).repeat(Math.max(0, (length - numStr.length()))) + numStr;
    }
}
