<?xml version="1.0" encoding="utf-8"?>
<Element>
  <Script>
    <Name>USToolbox\BarOrientation\BarOrientation.py</Name>
    <Title>Bar direction labeling</Title>
    <Version>1.0</Version>
    <Interactor>False</Interactor>
  </Script>
  <Page>
    <Name>Page1</Name>
    <Text>Bar direction labeling</Text>
    <Parameter>
      <Name>Mode3D</Name>
      <Text>Mode</Text>
      <Value>0</Value>
      <ValueType>RadioButtonGroup</ValueType>
      <Parameter>
        <Name>ModeFlat</Name>
        <Text>Flat</Text>
        <Value>0</Value>
        <ValueType>RadioButton</ValueType>
      </Parameter>
      <Parameter>
        <Name>Mode3DBtn</Name>
        <Text>3D</Text>
        <Value>1</Value>
        <ValueType>RadioButton</ValueType>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>AttributeID</Name>
      <Text>Target attribute number</Text>
      <Value>501</Value>
      <ValueType>Integer</ValueType>
      <MinValue>1</MinValue>
    </Parameter>
    <Parameter>
      <Name>Tolerance</Name>
      <Text>Tolerance</Text>
      <Value>6.35</Value>
      <ValueType>Length</ValueType>
    </Parameter>
    <Parameter>
      <Name>ShowSummary</Name>
      <Text>Show result after each selection</Text>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>Summary</Name>
      <Text>Tagged so far</Text>
      <Value></Value>
      <ValueType>Text</ValueType>
    </Parameter>
  </Page>
</Element>
