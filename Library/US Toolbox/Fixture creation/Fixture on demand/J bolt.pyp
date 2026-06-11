<?xml version="1.0" encoding="utf-8"?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd">
  <Script>
    <Name>USToolbox\Fixtures\JBoltFixture\JBoltFixture.py</Name>
    <Title>J-Bolt Fixture</Title>
    <Version>1.0</Version>
    <ReadLastInput>True</ReadLastInput>
  </Script>

  <Page>
    <Name>Page1</Name>
    <Text>J-Bolt Parameters</Text>
    <Parameters>

      <!-- ════════════════════════════════ Bolt dimensions ══ -->
      <Parameter>
        <Name>grp_dimensions</Name>
        <Text>Bolt dimensions</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>A</Name>
            <Text>Diameter (A)</Text>
            <Value>15.875</Value>
            <ValueType>Length</ValueType>
            <MinValue>6.35</MinValue>
            <MaxValue>101.6</MaxValue>
          </Parameter>
          <Parameter>
            <Name>B</Name>
            <Text>Total length (B)</Text>
            <Value>203.2</Value>
            <ValueType>Length</ValueType>
            <MinValue>50.8</MinValue>
            <MaxValue>1524.0</MaxValue>
          </Parameter>
          <Parameter>
            <Name>C</Name>
            <Text>Hook length (C)</Text>
            <Value>63.5</Value>
            <ValueType>Length</ValueType>
            <MinValue>12.7</MinValue>
            <MaxValue>304.8</MaxValue>
          </Parameter>
          <Parameter>
            <Name>D</Name>
            <Text>Thread length (D)</Text>
            <Value>76.2</Value>
            <ValueType>Length</ValueType>
            <MinValue>12.7</MinValue>
            <MaxValue>609.6</MaxValue>
          </Parameter>
          <Parameter>
            <Name>bend_radius</Name>
            <Text>Hook radius (Rb)</Text>
            <Value>25.4</Value>
            <ValueType>Length</ValueType>
            <MinValue>6.35</MinValue>
            <MaxValue>152.4</MaxValue>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ═══════════════════════════════════════ Output ══ -->
      <Parameter>
        <Name>grp_output</Name>
        <Text>Output</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>output_mode</Name>
            <Text>Create as</Text>
            <Value>0</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Parameters>
              <Parameter>
                <Name>output_mode_elements</Name>
                <Text>Elements</Text>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>output_mode_fixture</Name>
                <Text>Fixture</Text>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ══════════════════════════ Fixture properties ══ -->
      <Parameter>
        <Name>grp_fixture</Name>
        <Text>Fixture properties</Text>
        <ValueType>Expander</ValueType>
        <Visible>output_mode == 1</Visible>
        <Parameters>
          <Parameter>
            <Name>fixture_catalog</Name>
            <Text>Catalog name</Text>
            <Value>JBolts</Value>
            <ValueType>String</ValueType>
          </Parameter>
          <Parameter>
            <Name>fixture_name</Name>
            <Text>Name</Text>
            <Value>J-Bolt (A) x (B)</Value>
            <ValueType>String</ValueType>
          </Parameter>
          <Parameter>
            <Name>material</Name>
            <Text>Material</Text>
            <Value></Value>
            <ValueType>String</ValueType>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ═══════════════════════════════════ Options ══ -->
      <Parameter>
        <Name>grp_options</Name>
        <Text>Options</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>show_thread</Name>
            <Text>Show thread detail</Text>
            <Value>True</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>line_color</Name>
            <Text>Line colour</Text>
            <Value>16</Value>
            <ValueType>Color</ValueType>
          </Parameter>
        </Parameters>
      </Parameter>

    </Parameters>
  </Page>
</Element>