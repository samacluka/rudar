import { DATA_TYPE } from "../models";
import { GeneralUtil } from "./general-util";

interface MultiValue {
    dataTypeId?: number,
    dateValue: Date,
    stringValue: string,
    numberValue: number,
    booleanValue: boolean
}

export class ModelUtil {
    static getValueFromDataType<T extends MultiValue>(object: T, dataTypeId: number = undefined): Date | string | number | boolean | undefined {
        if (!object) return undefined;
        const dtId = dataTypeId ?? object.dataTypeId;
        if (dtId == DATA_TYPE.NUMBER) return object.numberValue;
        else if (dtId == DATA_TYPE.DATE) return object.dateValue;
        else if (dtId == DATA_TYPE.STRING) return object.stringValue;
        else if (dtId == DATA_TYPE.BOOLEAN) return object.booleanValue;
        return undefined;
    }

    static setValueFromDataType<T extends MultiValue>(object: T, newValue: any, dataTypeId: number = undefined): void {
        if (!object) return undefined;
        const dtId = object.dataTypeId ?? dataTypeId;
        if (dtId == DATA_TYPE.NUMBER) object.numberValue = newValue;
        else if (dtId == DATA_TYPE.DATE) object.dateValue = newValue;
        else if (dtId == DATA_TYPE.STRING) object.stringValue = newValue;
        else if (dtId == DATA_TYPE.BOOLEAN) object.booleanValue = newValue;
    }

    static formatValueFromDataType<T extends MultiValue>(object: T, dataTypeId: number = undefined): Date | string | number | boolean | undefined {
        if (!object) return undefined;
        const dtId = dataTypeId ?? object.dataTypeId;
        if (dtId == DATA_TYPE.NUMBER) {
            return GeneralUtil.roundToPrecision(object.numberValue);
        }
        else if (dtId == DATA_TYPE.DATE) {
            if (!object.dateValue) return undefined;
            const iso = (new Date(object.dateValue)).toISOString();
            return iso.substring(0, iso.indexOf('T'));
        }
        else if (dtId == DATA_TYPE.STRING) {
            if (!object.stringValue) return undefined;
            return object.stringValue.trim();
        }
        else if (dtId == DATA_TYPE.BOOLEAN) {
            return !!object.booleanValue ? true : false;
        }
        return undefined;
    }
}