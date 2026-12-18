<?xml version="1.0" encoding="utf-8"?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd">
    <Script>
        <Name>USToolbox\Release management\PlacementPerMark.py</Name>
        <Title>Separate marks</Title>
        <Version>14.0</Version>
        <ReadLastInput>True</ReadLastInput>
        <ShowFavoriteButtons>False</ShowFavoriteButtons>
    </Script>
    <Page>
        <Name>Page1</Name>
        <Text>Separate marks</Text>
        <Parameters>
            <Parameter>
                <Name>InfoText</Name>
                <Text>All bars in the open drawing files: each placement that shares a mark is recreated with its own mark (attributes are copied, labels are not). ESC ends.</Text>
                <ValueType>Text</ValueType>
            </Parameter>
            <Parameter>
                <Name>IncludePythonParts</Name>
                <Text>Include bars inside PythonParts</Text>
                <Value>False</Value>
                <ValueType>CheckBox</ValueType>
            </Parameter>
            <Parameter>
                <Name>DryRun</Name>
                <Text>Dry run (report only)</Text>
                <Value>False</Value>
                <ValueType>CheckBox</ValueType>
            </Parameter>
            <Parameter>
                <Name>SeparateRow</Name>
                <Text>Separate marks</Text>
                <ValueType>Row</ValueType>
                <Parameters>
                    <Parameter>
                        <Name>SeparateButton</Name>
                        <Text>Run</Text>
                        <EventId>1000</EventId>
                        <ValueType>Button</ValueType>
                    </Parameter>
                </Parameters>
            </Parameter>
        </Parameters>
    </Page>
</Element>
