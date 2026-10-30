<?xml version="1.0" encoding="utf-8"?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd">
  <Script>
    <Name>USToolbox\Fixtures\StuddedRail\StuddedRail.py</Name>
    <Title>Studded Rail</Title>
    <Version>1.0</Version>
    <ReadLastInput>True</ReadLastInput>
  </Script>

  <Page>
    <Name>Page1</Name>
    <Text>Studded rail</Text>
    <Parameters>

      <!-- ═══════════════════════════════════════ Fixtures ══ -->
      <Parameter>
        <Name>grp_fixtures</Name>
        <Text>Fixtures</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>rail_fixture_path</Name>
            <Text>Rail line fixture (.lfx)</Text>
            <Value></Value>
            <ValueType>String</ValueType>
            <ValueDialog>FixtureDialog</ValueDialog>
          </Parameter>
          <Parameter>
            <Name>stud_fixture_path</Name>
            <Text>Stud point fixture (.pfx)</Text>
            <Value></Value>
            <ValueType>String</ValueType>
            <ValueDialog>FixtureDialog</ValueDialog>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ════════════════════════════════════ Stud layout ══ -->
      <Parameter>
        <Name>grp_layout</Name>
        <Text>Stud layout</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>corner_distance</Name>
            <Text>Corner distance (A)</Text>
            <Value>152.4</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
          </Parameter>
          <Parameter>
            <Name>max_spacing</Name>
            <Text>Max spacing (B)</Text>
            <Value>609.6</Value>
            <ValueType>Length</ValueType>
            <MinValue>25.4</MinValue>
          </Parameter>
          <Parameter>
            <Name>corner_studs</Name>
            <Text>45° corner studs</Text>
            <Value>1</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ═══════════════════════════════ Stud orientation ══ -->
      <Parameter>
        <Name>grp_orientation</Name>
        <Text>Stud orientation</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>stud_angle</Name>
            <Text>Projection angle (α)</Text>
            <Value>0</Value>
            <ValueType>Angle</ValueType>
            <MinValue>-180</MinValue>
            <MaxValue>180</MaxValue>
          </Parameter>
          <Parameter>
            <Name>contact_mode</Name>
            <Text>Rail contact</Text>
            <Value>0</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Parameters>
              <Parameter>
                <Name>contact_mode_auto</Name>
                <Text>Auto (from rail)</Text>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>contact_mode_manual</Name>
                <Text>Manual</Text>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>
          <Parameter>
            <Name>rail_contact_offset</Name>
            <Text>Contact offset (h)</Text>
            <Value>25.4</Value>
            <ValueType>Length</ValueType>
            <Visible>contact_mode == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>contact_info</Name>
            <Text>Contact</Text>
            <Value></Value>
            <ValueType>String</ValueType>
            <Enable>False</Enable>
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
            <Name>create_as_pp</Name>
            <Text>Create as PythonPart</Text>
            <Value>1</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>layout_info</Name>
            <Text>Status</Text>
            <Value></Value>
            <ValueType>String</ValueType>
            <Enable>False</Enable>
          </Parameter>
        </Parameters>
      </Parameter>

    </Parameters>
  </Page>

  <Page>
    <Name>__HiddenPage__</Name>
    <Text></Text>
    <Parameters>
      <Parameter>
        <Name>input_mode</Name>
        <Text></Text>
        <Value>0</Value>
        <ValueType>Integer</ValueType>
      </Parameter>
      <Parameter>
        <Name>rail_path</Name>
        <Text></Text>
        <Value></Value>
        <ValueType>Polyline3D</ValueType>
      </Parameter>
    </Parameters>
  </Page>
</Element>
