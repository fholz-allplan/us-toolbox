<?xml version="1.0" encoding="utf-8"?>
<Element
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd">

    <Script>
        <Name>USToolbox\find-duplicate-fixtures\FindDuplicateFixtures.py</Name>
        <Title>Find Duplicate Fixtures</Title>
        <Version>1.0</Version>
        <ReadLastInput>True</ReadLastInput>
    </Script>

    <Page>
        <Name>Page1</Name>
        <Text>Find Duplicate Fixtures</Text>
        <Parameters>
            <Parameter>
                <Name>CompareByExpander</Name>
                <Text>Compare by</Text>
                <Value>False</Value>
                <ValueType>Expander</ValueType>

                <Parameter>
                    <Name>CompareInsertion</Name>
                    <Text>Insertion point</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>CompareCenter</Name>
                    <Text>Extents center</Text>
                    <Value>False</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>CompareOverlap</Name>
                    <Text>Overlapping extents</Text>
                    <Value>False</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
            </Parameter>

            <Parameter>
                <Name>SettingsExpander</Name>
                <Text>Settings</Text>
                <Value>False</Value>
                <ValueType>Expander</ValueType>

                <Parameter>
                    <Name>Tolerance</Name>
                    <Text>Tolerance</Text>
                    <Value>1</Value>
                    <ValueType>Length</ValueType>
                </Parameter>
                <Parameter>
                    <Name>SameNameOnly</Name>
                    <Text>Same-named fixtures only</Text>
                    <Value>False</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>NameAttribute</Name>
                    <Text>Name attribute</Text>
                    <Value>507</Value>
                    <ValueDialog>AttributeSelection</ValueDialog>
                    <ValueType>Integer</ValueType>
                    <Visible>SameNameOnly == True</Visible>
                </Parameter>
                <Parameter>
                    <Name>MarkerSize</Name>
                    <Text>Marker size (square side)</Text>
                    <Value>609.6</Value>
                    <ValueType>Length</ValueType>
                </Parameter>
            </Parameter>
        </Parameters>
    </Page>
</Element>