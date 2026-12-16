<?xml version="1.0" encoding="utf-8"?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2027/schemas/PythonPart.xsd">
    <Script>
        <Name>USToolbox\marking\Mark 1x1.py</Name>
        <Title>Mark 1x1</Title>
        <Version>1.1</Version>
        <ReadLastInput>True</ReadLastInput>
        <ShowFavoriteButtons>False</ShowFavoriteButtons>
    </Script>
    <Page>
        <Name>Page1</Name>
        <Text>Mark 1x1</Text>
        <Parameters>
            <Parameter>
                <Name>MarkExpander</Name>
                <Text>Mark</Text>
                <ValueType>Expander</ValueType>
                <Parameters>
                    <Parameter>
                        <Name>Prefix</Name>
                        <Text>Prefix</Text>
                        <Value>(none)</Value>
                        <ValueList>(none)|W-|FT-|C-|BT-|AS|LOC</ValueList>
                        <ValueType>StringComboBox</ValueType>
                    </Parameter>
                    <Parameter>
                        <Name>FirstMark</Name>
                        <Text>Next mark (number or letter)</Text>
                        <Value>1</Value>
                        <ValueType>String</ValueType>
                    </Parameter>
                    <Parameter>
                        <Name>MinDigits</Name>
                        <Text>Minimum digits (1 = no zeros, 3 = 001)</Text>
                        <Value>1</Value>
                        <MinValue>1</MinValue>
                        <MaxValue>10</MaxValue>
                        <ValueType>Integer</ValueType>
                    </Parameter>
                    <Parameter>
                        <Name>Suffix</Name>
                        <Text>Suffix</Text>
                        <Value>(none)</Value>
                        <ValueList>(none)|A|B|C</ValueList>
                        <ValueType>StringComboBox</ValueType>
                    </Parameter>
                    <Parameter>
                        <Name>MarkAttribute</Name>
                        <Text>Write mark to attribute</Text>
                        <Value>507</Value>
                        <ValueType>AttributeId</ValueType>
                        <ValueDialog>AttributeSelection</ValueDialog>
                    </Parameter>
                </Parameters>
            </Parameter>
        </Parameters>
    </Page>
    <Page>
        <Name>Page2</Name>
        <Text>Settings</Text>
        <Parameters>
            <Parameter>
                <Name>ShowLabels</Name>
                <Text>Show temporary mark text</Text>
                <Value>1</Value>
                <ValueType>CheckBox</ValueType>
            </Parameter>
            <Parameter>
                <Name>PrefixExpander</Name>
                <Text>Prefixes</Text>
                <ValueType>Expander</ValueType>
                <Parameters>
                    <Parameter>
                        <Name>PrefixListText</Name>
                        <Text>Current list</Text>
                        <Value>W-, FT-, C-, BT-, AS, LOC</Value>
                        <ValueType>String</ValueType>
                        <Enable>False</Enable>
                    </Parameter>
                    <Parameter>
                        <Name>NewPrefix</Name>
                        <Text>Prefix</Text>
                        <Value></Value>
                        <ValueType>String</ValueType>
                    </Parameter>
                    <Parameter>
                        <Name>PrefixButtonRow</Name>
                        <Text> </Text>
                        <ValueType>Row</ValueType>
                        <Parameters>
                            <Parameter>
                                <Name>AddPrefixButton</Name>
                                <Text>Add</Text>
                                <EventId>1001</EventId>
                                <ValueType>Button</ValueType>
                            </Parameter>
                            <Parameter>
                                <Name>RemovePrefixButton</Name>
                                <Text>Remove</Text>
                                <EventId>1002</EventId>
                                <ValueType>Button</ValueType>
                            </Parameter>
                        </Parameters>
                    </Parameter>
                </Parameters>
            </Parameter>
            <Parameter>
                <Name>SuffixExpander</Name>
                <Text>Suffixes</Text>
                <ValueType>Expander</ValueType>
                <Parameters>
                    <Parameter>
                        <Name>SuffixListText</Name>
                        <Text>Current list</Text>
                        <Value>A, B, C</Value>
                        <ValueType>String</ValueType>
                        <Enable>False</Enable>
                    </Parameter>
                    <Parameter>
                        <Name>NewSuffix</Name>
                        <Text>Suffix</Text>
                        <Value></Value>
                        <ValueType>String</ValueType>
                    </Parameter>
                    <Parameter>
                        <Name>SuffixButtonRow</Name>
                        <Text> </Text>
                        <ValueType>Row</ValueType>
                        <Parameters>
                            <Parameter>
                                <Name>AddSuffixButton</Name>
                                <Text>Add</Text>
                                <EventId>1003</EventId>
                                <ValueType>Button</ValueType>
                            </Parameter>
                            <Parameter>
                                <Name>RemoveSuffixButton</Name>
                                <Text>Remove</Text>
                                <EventId>1004</EventId>
                                <ValueType>Button</ValueType>
                            </Parameter>
                        </Parameters>
                    </Parameter>
                </Parameters>
            </Parameter>
        </Parameters>
    </Page>
</Element>
